import { useEffect, useState } from "react";
import "./App.css";

// name, label, slider min, slider max, step
const FIELDS = [
  ["Age", "Age", 18, 100, 1],
  ["AnnualIncome", "Annual income", 0, 200000, 1000],
  ["SpendingScore", "Spending score", 1, 100, 1],
  ["PurchaseFrequency", "Purchases per year", 0, 60, 1],
  ["AveragePurchaseValue", "Average purchase value", 0, 500, 5],
];
const sample = (...v) => Object.fromEntries(FIELDS.map((f, i) => [f[0], v[i]]));
const SAMPLES = {
  "Big spender": sample(42, 106000, 83, 36, 320),
  "Young shopper": sample(23, 39000, 80, 30, 110),
  "Budget buyer": sample(46, 32000, 24, 9, 50),
};

function savedTheme() {
  return localStorage.getItem("theme") ||
    (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
}

export default function App() {
  const [theme, setTheme] = useState(savedTheme);
  const [values, setValues] = useState(SAMPLES["Big spender"]);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem("theme", theme);
  }, [theme]);

  // Changing an input clears the old prediction
  function change(next) {
    setValues(next);
    setResult(null);
    setError("");
  }

  async function predict(e) {
    e.preventDefault();
    setLoading(true);
    setError("");
    const sent = Object.fromEntries(Object.entries(values).map(([k, v]) => [k, Number(v)]));
    try {
      const res = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(sent),
      });
      if (!res.ok) throw new Error(res.status);
      setResult({ ...(await res.json()), sent });
    } catch {
      setResult(null);
      setError("Prediction failed. Check that the API is running and the values are valid, then try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page" style={{ "--seg": result?.colour ?? "#6366f1" }}>
      <header>
        <div>
          <h1>Customer segments</h1>
          <p>Enter a customer’s details to predict their group.</p>
        </div>
        <button onClick={() => setTheme(theme === "dark" ? "light" : "dark")}>
          {theme === "dark" ? "☀️ Light" : "🌙 Black"}
        </button>
      </header>

      <main>
        <form className="card" onSubmit={predict}>
          <fieldset disabled={loading}>
            <div className="chips">
              {Object.entries(SAMPLES).map(([name, v]) => (
                <button type="button" key={name} onClick={() => change(v)}>{name}</button>
              ))}
            </div>
            {FIELDS.map(([name, label, min, max, step]) => (
              <div className="field" key={name}>
                <label htmlFor={name}>{label}</label>
                <input id={name} type="number" min={min} step="any" required
                  max={name === "Age" || name === "SpendingScore" ? max : undefined}
                  value={values[name]}
                  onChange={(e) => change({ ...values, [name]: e.target.value })} />
                <input type="range" aria-label={label} min={min} max={max} step={step}
                  value={values[name] || min}
                  onChange={(e) => change({ ...values, [name]: e.target.value })} />
              </div>
            ))}
            <button className="primary">{loading ? "Predicting…" : "Predict segment"}</button>
          </fieldset>
        </form>

        <section className="card result" aria-live="polite">
          {loading ? (
            <div className="center"><div className="spin" /><p>Running the model…</p></div>
          ) : result ? (
            <div className="reveal">
              <div className="badge">{result.segment}</div>
              <p>{result.action}</p>
              {FIELDS.map(([name, label]) => {
                const you = result.sent[name], typical = result.typical[name];
                const top = Math.max(you, typical) || 1;
                return (
                  <div className="compare" key={name}>
                    <b>{label}</b>
                    <div className="bar you" style={{ width: `${(you / top) * 100}%` }} />
                    <div className="bar" style={{ width: `${(typical / top) * 100}%` }} />
                    <small>This customer {you.toLocaleString()}, segment average {typical.toLocaleString()}</small>
                  </div>
                );
              })}
            </div>
          ) : (
            <div className="center">
              <p>{error || "Pick a sample or enter values, then select “Predict segment”."}</p>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}