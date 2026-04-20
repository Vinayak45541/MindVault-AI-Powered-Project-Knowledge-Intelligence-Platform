function DecisionsPanel({
  decisions
}) {

  return (

    <div style={{
      marginTop: "20px"
    }}>

      <h3>
        Recent Decisions
      </h3>



      {decisions.length === 0 && (

        <p>
          No decisions found.
        </p>

      )}



      {decisions.map(d => (

        <div
          key={d.decision_id}
          style={{
            border:
              "1px solid #ccc",
            padding: "8px",
            marginBottom: "8px"
          }}
        >

          <strong>
            {d.module}
          </strong>

          <p>
            {d.decision_text}
          </p>

        </div>

      ))}

    </div>

  );

}

export default DecisionsPanel;