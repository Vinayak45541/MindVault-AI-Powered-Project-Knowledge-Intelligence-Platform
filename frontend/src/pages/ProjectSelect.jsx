import { useNavigate, useParams } from "react-router-dom";

function ProjectSelect() {

  const navigate = useNavigate();
  const { empId } = useParams();



  const employees = {

    emp1: ["alpha"],

    emp2: ["beta"],

    emp3: ["gamma"],

    emp4: ["alpha", "beta"],

    emp5: ["gamma"]

  };



  const projects = employees[empId] || [];



  return (

    <div className="page-container">

      <h1 className="page-title">

        Select Project

      </h1>



      <div className="card-grid">

        {projects.map(project => (

          <div

            key={project}

            className="employee-card"

            onClick={() =>

              navigate(`/dashboard/${project}`)

            }

          >

            <h2>

              Project {project.toUpperCase()}

            </h2>

          </div>

        ))}

      </div>

    </div>

  );

}

export default ProjectSelect;