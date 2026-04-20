function TimelineBox({
  timeline
}) {

  if (!timeline)
    return null;



  return (

    <div style={{
      marginTop: "20px",
      border: "1px solid #ccc",
      padding: "15px",
      backgroundColor: "#fafafa"
    }}>

      <h3>
        Timeline
      </h3>



      <p>
        Start:
        {timeline.start_date}
      </p>



      <p>
        Deadline:
        {timeline.deadline}
      </p>



      <p>
        Duration:
        {timeline.duration_days}
        days
      </p>

    </div>

  );

}

export default TimelineBox;