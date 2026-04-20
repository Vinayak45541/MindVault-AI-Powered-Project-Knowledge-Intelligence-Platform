import { useState } from "react";
import ModuleCard from "./ModuleCard";

function Modules({ modules, timeline }) {

  const [expandedModules,
         setExpandedModules] = useState([]);

  function toggleModule(id) {

    setExpandedModules(prev => {

      if (prev.includes(id)) {

        return prev.filter(
          m => m !== id
        );

      }

      return [...prev, id];

    });

  }



  return (

    <div>

      <h2 style={{
        marginTop: "30px"
      }}>
        Modules
      </h2>



      {modules.map(module => (

        <ModuleCard
          key={module.module_id}
          module={module}
          timeline={timeline}
          expanded={
            expandedModules.includes(
              module.module_id
            )
          }
          onToggle={toggleModule}
        />

      ))}

    </div>

  );

}

export default Modules;