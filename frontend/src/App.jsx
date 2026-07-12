import { useState, useEffect } from "react";
import axios from "axios";

const base = axios.create({ baseURL: "/api" });

export default function App() {
  const [health, setHealth] = useState(null);
  const [nodes, setNodes] = useState([]);
  const [to, setTo] = useState("n1");
  const [payload, setPayload] = useState("hello mesh");
  const [sendOut, setSendOut] = useState(null);

  const load = async () => {
    const [h, n] = await Promise.all([base.get("/health"), base.get("/nodes")]);
    setHealth(h.data);
    setNodes(n.data);
  };

  useEffect(() => {
    void load();
    const t = setInterval(load, 3000);
    return () => clearInterval(t);
  }, []);

  const send = async () => {
    const r = await base.post("/mesh/send", { to_node: to, payload });
    setSendOut(r.data);
  };

  return (
    <div>
      <div className="topbar">
        <div className="brand">
          <div className="logo" />
          <div>
            <h1>Nexus 6</h1>
            <div className="sub">planetary mesh radio network</div>
          </div>
        </div>
        <div className="chips">
          <div className={`chip ${health?.status === 'ok' ? 'ok' : 'bad'}`}>{health?.status ?? 'checking'}</div>
          <div className="chip">peers {health?.peers ?? '—'}</div>
        </div>
      </div>

      <div className="main">
        <div className="panel panel-wide">
          <div className="row">
            <div className="card">
              <div className="sub">Nodes</div>
              <div className="value">{String(nodes.length)}</div>
            </div>
            <div className="card">
              <div className="sub">Service</div>
              <div className="value" style={{ fontSize: 22 }}>{health?.service ?? '—'}</div>
            </div>
          </div>
        </div>

        <div className="panel">
          <div className="sub">Send mesh message</div>
          <div style={{ display: 'grid', gap: 10 }}>
            <input value={to} onChange={(e) => setTo(e.target.value)} placeholder="to node" />
            <textarea value={payload} onChange={(e) => setPayload(e.target.value)} placeholder="payload" />
            <button onClick={send}>Transmit</button>
            <pre style={{ fontSize: 12, color: '#9aa7b2' }}>{sendOut ? JSON.stringify(sendOut, null, 2) : '—'}</pre>
          </div>
        </div>

        <div className="panel">
          <div className="sub">Node registry</div>
          {nodes.map((n) => (
            <div className="card" key={n.id}>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <div>
                  <div>{n.name || n.id}</div>
                  <div className="sub">{n.kind} — {n.endpoint}</div>
                </div>
                <div className={`chip ${n.status === 'online' ? 'ok' : 'bad'}`}>{n.status}</div>
              </div>
              <div style={{ marginTop: 6 }}>
                <div className="stage"><div style={{ width: n.status === 'online' ? '82%' : '6%' }} /></div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
