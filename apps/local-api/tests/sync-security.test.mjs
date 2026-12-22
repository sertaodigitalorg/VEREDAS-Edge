import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { rmSync } from 'node:fs';

const edgePort = 19180;
const mockCorePort = 19181;
const dbPath = join(tmpdir(), `veredas-edge-sync-test-${Date.now()}.sqlite`);
const localToken = 'edge-local-test-token';
const coreToken = 'core-sync-test-token';
const allowedOrigin = 'https://edge-admin.example.org';

const receivedByCore = [];
let mockCoreMode = 'accept'; // 'accept' | 'conflict' | 'unavailable'

const mockCore = createServer(async (req, res) => {
  const chunks = [];
  for await (const chunk of req) chunks.push(chunk);
  const body = JSON.parse(Buffer.concat(chunks).toString('utf8'));
  receivedByCore.push({ auth: req.headers.authorization, body });

  if (mockCoreMode === 'conflict') {
    res.writeHead(409, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'payload_conflict' }));
    return;
  }
  if (mockCoreMode === 'unavailable') {
    res.writeHead(503, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'service_unavailable' }));
    return;
  }
  res.writeHead(202, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ status: 'accepted', eventId: body.eventId }));
});

await new Promise((resolve) => mockCore.listen(mockCorePort, '127.0.0.1', resolve));

const edgeProc = spawn(process.execPath, ['src/server.js'], {
  cwd: new URL('..', import.meta.url),
  env: {
    ...process.env,
    PORT: String(edgePort),
    EDGE_DB_PATH: dbPath,
    EDGE_LOCAL_API_TOKEN: localToken,
    EDGE_ALLOWED_ORIGINS: allowedOrigin,
    CORE_SYNC_URL: `http://127.0.0.1:${mockCorePort}/api/v1/sync`,
    CORE_SYNC_TOKEN: coreToken,
    SYNC_FLUSH_INTERVAL_MS: '600000',
    SYNC_MAX_RETRIES: '2',
    SYNC_BACKOFF_BASE_MS: '50',
    SYNC_BACKOFF_MAX_MS: '100',
    MAX_BODY_BYTES: '1024'
  },
  stdio: ['ignore', 'pipe', 'pipe']
});

await new Promise((resolve, reject) => {
  const timer = setTimeout(() => reject(new Error('Edge startup timeout')), 5000);
  edgeProc.stdout.on('data', (chunk) => {
    if (chunk.toString().includes(String(edgePort))) {
      clearTimeout(timer);
      resolve();
    }
  });
  edgeProc.stderr.on('data', (chunk) => console.error('[EDGE ERR]', chunk.toString()));
  edgeProc.on('exit', (code) => {
    clearTimeout(timer);
    reject(new Error(`Edge exited prematurely: ${code}`));
  });
});

const base = `http://127.0.0.1:${edgePort}`;
const authHeaders = {
  'Content-Type': 'application/json',
  Authorization: `Bearer ${localToken}`,
  Origin: allowedOrigin
};

try {
  // 1. Unauthenticated request rejected with 401 and no wildcard CORS
  const unauth = await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Origin: 'https://evil.example.net' },
    body: JSON.stringify({})
  });
  assert.equal(unauth.status, 401);
  assert.equal(unauth.headers.get('access-control-allow-origin'), null);

  // 2. Malformed JSON -> 400 (never 500 with parser stack/detail)
  const badJson = await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: '{invalid-json'
  });
  assert.equal(badJson.status, 400);
  assert.equal(badJson.headers.get('access-control-allow-origin'), allowedOrigin);

  // 3. Oversized payload -> 413
  const big = await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ data: 'x'.repeat(2048) })
  });
  assert.equal(big.status, 413);

  // 4. Invalid contract (non-ISO occurredAt) -> 422
  const badContract = await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({
      eventId: 'evt-bad-date',
      event: 'passageiro_confirmado',
      edgeId: 'veiculo-01',
      occurredAt: 'data-invalida',
      payload: { ok: true }
    })
  });
  assert.equal(badContract.status, 422);

  // 5. Valid enqueue -> 202, identical replay -> 200 duplicate, collision -> 409 conflict
  const validBody = {
    contractVersion: '1.0',
    eventId: 'evt-ok-1',
    event: 'passageiro_confirmado',
    edgeId: 'veiculo-01',
    occurredAt: '2026-12-18T18:00:00Z',
    payload: { passageiroId: 101, rotaId: 4 }
  };
  const q1 = await fetch(`${base}/api/v1/sync`, { method: 'POST', headers: authHeaders, body: JSON.stringify(validBody) });
  assert.equal(q1.status, 202);

  const q2 = await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ ...validBody, payload: { rotaId: 4, passageiroId: 101 } })
  });
  assert.equal(q2.status, 200);
  assert.equal((await q2.json()).status, 'duplicate');

  const q3 = await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ ...validBody, payload: { passageiroId: 999, rotaId: 99 } })
  });
  assert.equal(q3.status, 409);
  assert.equal((await q3.json()).error, 'payload_conflict');

  // 6. Flush sends Bearer token to Core and marks synced
  const flush1 = await fetch(`${base}/api/v1/sync/flush`, { method: 'POST', headers: authHeaders });
  assert.equal(flush1.status, 200);
  const f1Json = await flush1.json();
  assert.equal(f1Json.results[0].status, 'synced');
  assert.equal(receivedByCore[0].auth, `Bearer ${coreToken}`);
  assert.equal(receivedByCore[0].body.contractVersion, '1.0');

  // 7. Permanent 409 from Core moves item directly to dead_letter (no infinite retry)
  mockCoreMode = 'conflict';
  await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ ...validBody, eventId: 'evt-perm-409' })
  });
  const flush2 = await fetch(`${base}/api/v1/sync/flush`, { method: 'POST', headers: authHeaders });
  const f2Json = await flush2.json();
  assert.equal(f2Json.results[0].status, 'dead_letter');

  // 8. Transient 503 marks failed with backoff, and telemetry does not leak storage.path
  mockCoreMode = 'unavailable';
  await fetch(`${base}/api/v1/sync`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ ...validBody, eventId: 'evt-temp-503' })
  });
  const flush3 = await fetch(`${base}/api/v1/sync/flush`, { method: 'POST', headers: authHeaders });
  const f3Json = await flush3.json();
  assert.equal(f3Json.results[0].status, 'failed');

  const tel = await fetch(`${base}/api/v1/telemetry/recent`, { headers: authHeaders });
  assert.equal(tel.status, 200);
  const telJson = await tel.json();
  assert.equal('path' in telJson.storage, false);

  console.log('EDGE_SYNC_SECURITY_TESTS_OK (8/8 scenarios passed)');
} finally {
  edgeProc.kill();
  mockCore.close();
  await new Promise((r) => setTimeout(r, 200));
  for (const suffix of ['', '-wal', '-shm']) {
    try { rmSync(dbPath + suffix, { force: true }); } catch {}
  }
}
