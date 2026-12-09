const stats = [
  { label: "Overdue accounts", value: "—", note: "Connect account API" },
  { label: "High-priority cases", value: "—", note: "Connect risk scoring" },
  { label: "Field assignments", value: "—", note: "Connect allocation API" },
  { label: "Recovered this month", value: "—", note: "Connect payment API" }
];

export default function App() {
  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand-mark">R</div>
        <div><strong>RecoverIQ</strong><span>Recovery operations</span></div>
        <div className="status">Backend scaffold</div>
      </header>
      <section className="intro">
        <p className="eyebrow">LENDER OPERATIONS OVERVIEW</p>
        <h1>Recovery, made more intelligent.</h1>
        <p className="subheading">Prioritize overdue accounts, coordinate field and digital follow-ups, and track every case in one place.</p>
      </section>
      <section className="stats">
        {stats.map((stat) => <article className="stat" key={stat.label}>
          <span>{stat.label}</span><strong>{stat.value}</strong><small>{stat.note}</small>
        </article>)}
      </section>
      <section className="panel">
        <div><p className="eyebrow">GETTING STARTED</p><h2>Your workspace is ready for integration.</h2></div>
        <p>Next: connect the FastAPI endpoints, load synthetic demo accounts, and build the case-management workflow.</p>
        <a href="http://localhost:8000/docs" target="_blank" rel="noreferrer">Open API documentation ↗</a>
      </section>
      <footer>RecoverIQ · Hackathon prototype · Use synthetic data only</footer>
    </main>
  );
}
