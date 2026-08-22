import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

type Dimension = { score: number; relevant: boolean; evidence: string; issues: string[] };
type Result = { overall_score: number; grade: string; confidence: number; task_type: string; dimensions: Record<string, Dimension> };
type HistoryEntry = {
  id: string;
  prompt: string;
  createdAt: string;
  result?: Result;
  improved?: string;
};

const HISTORY_STORAGE_KEY = "prompt-evaluator-history";
const MAX_HISTORY_ENTRIES = 30;

function loadHistory(): HistoryEntry[] {
  try {
    const saved = window.localStorage.getItem(HISTORY_STORAGE_KEY);
    const history = saved ? JSON.parse(saved) : [];
    return Array.isArray(history) ? history : [];
  } catch {
    return [];
  }
}

function historyDate(timestamp: string) {
  return new Intl.DateTimeFormat(undefined, { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }).format(new Date(timestamp));
}

function App() {
  const [prompt, setPrompt] = useState("Write Python code that reads a CSV and loads it into BigQuery.");
  const [result, setResult] = useState<Result>();
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState<HistoryEntry[]>(loadHistory);
  const [selectedHistoryId, setSelectedHistoryId] = useState<string>();

  useEffect(() => {
    window.localStorage.setItem(HISTORY_STORAGE_KEY, JSON.stringify(history));
  }, [history]);

  function saveToHistory(savedPrompt: string, update: Pick<HistoryEntry, "result" | "improved">) {
    const now = new Date().toISOString();
    const existingId = history.find(entry => entry.id === selectedHistoryId && entry.prompt === savedPrompt)?.id;
    const entryId = existingId || crypto.randomUUID();
    setSelectedHistoryId(entryId);
    setHistory(entries => {
      const existing = entries.find(entry => entry.id === entryId);
      const entry: HistoryEntry = existing
        ? { ...existing, ...update }
        : { id: entryId, prompt: savedPrompt, createdAt: now, ...update };
      return [entry, ...entries.filter(item => item.id !== entry.id)].slice(0, MAX_HISTORY_ENTRIES);
    });
  }

  function restoreHistory(entry: HistoryEntry) {
    setPrompt(entry.improved ? `${entry.prompt}\n\nImproved prompt\n${entry.improved}` : entry.prompt);
    setResult(entry.result);
    setError("");
    setSelectedHistoryId(entry.id);
  }

  async function call(path: string, requestPrompt: string) {
    const response = await fetch(`http://${window.location.hostname}:8000${path}`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ prompt: requestPrompt }) });
    if (!response.ok) throw new Error((await response.json()).detail || "Request failed");
    return response.json();
  }
  async function evaluate() {
    const requestPrompt = prompt;
    setLoading(true); setError("");
    try {
      const evaluation = await call("/evaluate", requestPrompt);
      setResult(evaluation);
      saveToHistory(requestPrompt, { result: evaluation });
    } catch (e) { setError(e instanceof Error ? e.message : "Request failed"); } finally { setLoading(false); }
  }
  async function improve() {
    const requestPrompt = prompt;
    setLoading(true); setError("");
    try {
      const improvedPrompt = (await call("/improve", requestPrompt)).improved_prompt;
      setPrompt(`${requestPrompt}\n\nImproved prompt\n${improvedPrompt}`);
      saveToHistory(requestPrompt, { improved: improvedPrompt });
    } catch (e) { setError(e instanceof Error ? e.message : "Request failed"); } finally { setLoading(false); }
  }
  return <div className="app-shell"><aside className="sidebar"><div className="brand"><span className="brand-mark">✦</span><div><strong>Prompt Evaluator</strong><small>Evidence-first assessment</small></div></div><div className="history-heading"><h2>History</h2><span aria-label={`${history.length} saved prompts`}>{history.length}</span></div><nav className="history-list" aria-label="Prompt history">{history.length ? history.map(entry => <button key={entry.id} className={`history-item ${selectedHistoryId === entry.id ? "selected" : ""}`} onClick={() => restoreHistory(entry)}><span className="history-prompt">{entry.prompt}</span><span className="history-meta">{entry.result && <b>{entry.result.overall_score.toFixed(1)}/10</b>}<span>{historyDate(entry.createdAt)}</span></span></button>) : <p className="empty-history">Your completed evaluations and improvements will be saved here.</p>}</nav></aside><main><header><p className="eyebrow">Evidence-first assessment</p><h1>Evaluate a prompt</h1><p className="subtitle">Understand what makes your instructions clear, specific, and effective.</p></header><section className="prompt-card"><label htmlFor="prompt">Prompt</label><textarea id="prompt" value={prompt} onChange={e => { setPrompt(e.target.value); setSelectedHistoryId(undefined); }} /><section className="actions"><button onClick={evaluate} disabled={loading || !prompt.trim()}>{loading ? "Evaluating…" : "Evaluate prompt"}</button><button className="secondary" onClick={improve} disabled={loading || !prompt.trim()}>Improve prompt</button></section></section>{error && <p className="error">{error}</p>}{result && <><div className="result-heading"><h2>Evaluation results</h2><span className="task-badge">{result.task_type.replaceAll("_", " ")}</span></div><section className="summary"><div><small>OVERALL SCORE</small><strong>{result.overall_score.toFixed(1)}<em>/10</em></strong></div><div><small>GRADE</small><strong>{result.grade}</strong></div><div><small>CONFIDENCE</small><strong>{Math.round(result.confidence * 100)}%</strong></div></section><h2 className="section-title">Dimensions</h2><section className="dimensions">{Object.entries(result.dimensions).map(([name, d]) => <article key={name}><div><b>{name.replaceAll("_", " ")}</b><span>{d.score.toFixed(1)}</span></div><meter min="0" max="10" value={d.score} /><small>{d.relevant ? d.evidence : "Not relevant to this task"}</small></article>)}</section></>}</main></div>;
}

createRoot(document.getElementById("root")!).render(<App />);
