function Contributors({
  contributors
}) {

  if (contributors.length === 0)
    return null;



  return (

    <div style={{
      marginTop: "20px",
      padding: "15px",
      border: "1px solid #ccc",
      backgroundColor: "#f9f9f9"
    }}>

      <h3>
        Contributors
      </h3>



      <div style={{
        display: "flex",
        flexWrap: "wrap",
        gap: "15px"
      }}>

        {contributors.map((c, i) => (

          <div
            key={i}
            style={{
              border: "1px solid #ddd",
              padding: "10px",
              width: "180px",
              backgroundColor: "#fff"
            }}
          >

            <strong>
              {c.name}
            </strong>

            <p>
              {c.role}
            </p>

          </div>

        ))}

      </div>

    </div>

  );

}

export default Contributors;