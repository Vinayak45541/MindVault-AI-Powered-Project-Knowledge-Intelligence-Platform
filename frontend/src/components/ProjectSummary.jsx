function ProjectSummary({
  projectId,
  modules,
  timeline
}) {

  if (!timeline) return null;



  return (

    <div style={{
      marginTop: "20px",
      padding: "15px",
      border: "1px solid #ccc",
      backgroundColor: "#f0f4f8"
    }}>

      <h3>
        Project Summary
      </h3>



      <div style={{
        display: "flex",
        gap: "20px",
        flexWrap: "wrap"
      }}>



        <div>
          <strong>Project ID:</strong>
          <p>{projectId}</p>
        </div>



        <div>
          <strong>Total Modules:</strong>
          <p>{modules.length}</p>
        </div>



        <div>
          <strong>Duration:</strong>
          <p>
            {timeline.duration_days} days
          </p>
        </div>



      </div>

    </div>

  );

}

export default ProjectSummary;