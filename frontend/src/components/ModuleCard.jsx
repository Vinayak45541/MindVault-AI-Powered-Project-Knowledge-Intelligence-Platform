function ModuleCard({
  module,
  timeline,
  expanded,
  onToggle
}) {

  return (

    <div
      style={{
        border: "1px solid #000",
        marginBottom: "15px",
        backgroundColor: "#f5f5f5"
      }}
    >



      <div
        onClick={() =>
          onToggle(module.module_id)
        }
        style={{
          padding: "12px",
          cursor: "pointer",
          backgroundColor: "#e0e0e0",
          display: "flex",
          alignItems: "center",
          gap: "15px"
        }}
      >



        <div style={{
          minWidth: "200px",
          fontWeight: "bold"
        }}>
          {module.name}
        </div>



        <div style={{
          flex: 1,
          height: "18px",
          backgroundColor: "#ddd"
        }}>

          <div style={{
            width:
              `${module.progress}%`,
            height: "100%",
            backgroundColor:
              module.progress === 100
                ? "#4CAF50"
                : "#ff9800",
            color: "white",
            textAlign: "center",
            fontSize: "12px"
          }}>
            {module.progress}%
          </div>

        </div>



        <div>
          {expanded ? "▲" : "▼"}
        </div>

      </div>



      {expanded && (

        <div style={{
          padding: "15px"
        }}>

          <p>
            Status:
            {module.status}
          </p>



          <p>
            Technologies:
            {(module.technologies || [])
              .join(", ")}
          </p>

        </div>

      )}

    </div>

  );

}

export default ModuleCard;