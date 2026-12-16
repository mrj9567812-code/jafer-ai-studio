"use client";

import { FormEvent, useState } from "react";

type Scene = {
  scene_number: number;
  duration_seconds: number;
  visual_direction: string;
  camera_direction: string;
};

type Storyboard = {
  prompt: string;
  total_duration_seconds: number;
  aspect_ratio: string;
  scenes: Scene[];
  status: string;
};

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export default function Home() {
  const [prompt, setPrompt] = useState("");
  const [duration, setDuration] = useState(20);
  const [aspect, setAspect] = useState("16:9");
  const [storyboard, setStoryboard] = useState<Storyboard | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setStoryboard(null);

    try {
      const response = await fetch(`${API_URL}/api/v1/storyboard`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          prompt,
          duration_seconds: duration,
          aspect_ratio: aspect,
        }),
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail?.[0]?.msg ?? data.detail ?? "Could not plan this video.");
      }
      setStoryboard(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "The API is not reachable. Start the backend and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="shell">
      <nav className="nav">
        <a className="brand" href="#"><span className="brand-mark">J</span> Jafer <b>AI Studio</b></a>
        <span className="nav-pill"><i /> Agent workspace · Preview</span>
      </nav>

      <section className="hero">
        <div className="eyebrow"><span>✦</span> YOUR CREATIVE AI WORKSPACE</div>
        <h1>Ideas into motion.<br /><span>Made with AI.</span></h1>
        <p className="intro">Describe the video you imagine. Your AI agent will turn the idea into a scene-by-scene production plan.</p>
      </section>

      <section className="workspace">
        <form className="prompt-card" onSubmit={handleSubmit}>
          <div className="card-heading">
            <div><span className="step">01</span><h2>Describe your video</h2></div>
            <span className="free-tag">20 SEC MAX</span>
          </div>
          <label htmlFor="prompt">YOUR CREATIVE PROMPT</label>
          <textarea
            id="prompt"
            value={prompt}
            onChange={(event) => setPrompt(event.target.value)}
            minLength={8}
            maxLength={1200}
            placeholder="A cinematic drone shot over a futuristic Lahore at sunset, glowing skyline, flying vehicles, atmospheric clouds..."
            required
          />
          <div className="counter">{prompt.length}/1200 characters</div>

          <div className="settings">
            <div className="setting">
              <label htmlFor="duration">VIDEO LENGTH</label>
              <select id="duration" value={duration} onChange={(event) => setDuration(Number(event.target.value))}>
                <option value={5}>5 seconds</option>
                <option value={10}>10 seconds</option>
                <option value={15}>15 seconds</option>
                <option value={20}>20 seconds</option>
              </select>
            </div>
            <div className="setting">
              <label htmlFor="aspect">ASPECT RATIO</label>
              <select id="aspect" value={aspect} onChange={(event) => setAspect(event.target.value)}>
                <option value="16:9">Landscape · 16:9</option>
                <option value="9:16">Portrait · 9:16</option>
                <option value="1:1">Square · 1:1</option>
              </select>
            </div>
          </div>

          <button className="generate" type="submit" disabled={loading || prompt.trim().length < 8}>
            {loading ? "Planning your scenes…" : "✦  Create my storyboard"}
            {!loading && <span>→</span>}
          </button>
          <p className="note">Preview phase: storyboard planning only. Video rendering will be connected in a later phase.</p>
        </form>

        <aside className="side-card">
          <div className="side-icon">✧</div>
          <p className="side-kicker">THE CREATIVE PROCESS</p>
          <h3>From a thought<br />to a visual story.</h3>
          <div className="process">
            <div><span>1</span><section><b>Understand</b><small>Interpret your creative direction</small></section></div>
            <div><span>2</span><section><b>Storyboard</b><small>Break the idea into timed scenes</small></section></div>
            <div><span>3</span><section><b>Generate</b><small>Render scenes with a cloud GPU model</small></section></div>
            <div><span>4</span><section><b>Export</b><small>Combine scenes into your video</small></section></div>
          </div>
          <div className="side-foot"><span className="pulse" /> VIDEO AGENT · PHASE 1</div>
        </aside>
      </section>

      {error && <div className="message error" role="alert">{error}</div>}

      {storyboard && (
        <section className="results">
          <div className="result-title"><div><span className="step">02</span><h2>Your storyboard</h2></div><span className="status">PLAN READY</span></div>
          <p className="result-prompt">“{storyboard.prompt}”</p>
          <div className="scene-grid">
            {storyboard.scenes.map((scene) => (
              <article className="scene" key={scene.scene_number}>
                <div className="scene-top"><span>SCENE {String(scene.scene_number).padStart(2, "0")}</span><b>{scene.duration_seconds}s</b></div>
                <p>{scene.visual_direction}</p>
                <small>CAMERA · {scene.camera_direction}</small>
              </article>
            ))}
          </div>
          <p className="note">This is a production plan, not a rendered video. Cloud GPU generation is not connected yet.</p>
        </section>
      )}

      <footer><span>JAFFER AI STUDIO</span><span>Built for ideas without limits.</span></footer>
    </main>
  );
}
