import { useNavigate } from "react-router-dom";

function EmployeeSelect() {

  const navigate = useNavigate();

  // Static employee list
  // (Later we can move to DB if needed)

  const employees = [

    {
      id: "emp1",
      name: "Employee 1",
      projects: ["alpha"]
    },

    {
      id: "emp2",
      name: "Employee 2",
      projects: ["beta"]
    },

    {
      id: "emp3",
      name: "Employee 3",
      projects: ["gamma"]
    },

    {
      id: "emp4",
      name: "Employee 4",
      projects: ["alpha", "beta"]
    },

    {
      id: "emp5",
      name: "Employee 5",
      projects: ["gamma"]
    }

  ];



  function handleEmployeeClick(employee) {

    // Navigate to first assigned project
   navigate(`/projects/${employee.id}`);

  }



  return (

    <div className="page-container">

      <h1 className="page-title">

        Select Employee

      </h1>



      <div className="card-grid">

        {employees.map(emp => (

          <div

            key={emp.id}

            className="employee-card"

            onClick={() =>

              handleEmployeeClick(emp)

            }

          >

            <h2>

              {emp.name}

            </h2>

            <p>

              Assigned Projects:

              {emp.projects.join(", ")}

            </p>

          </div>

        ))}

      </div>

    </div>

  );

}

export default EmployeeSelect;