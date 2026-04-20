import { useState } from "react";
import DecisionsPanel from "./DecisionsPanel";

function ChatPanel({
  projectId,
  decisions
}) {

  const [question, setQuestion] =
    useState("");

  const [response, setResponse] =
    useState(null);

  const [chatOpen, setChatOpen] =
    useState(true);

  const API_BASE =
    "http://127.0.0.1:8000";



  async function handleAsk() {

    if (!question.trim())
      return;



    const res =
      await fetch(
        `${API_BASE}/chat`,
        {
          method: "POST",
          headers: {
            "Content-Type":
              "application/json"
          },
          body: JSON.stringify({
            question
          })
        }
      );

    const data =
      await res.json();

    setResponse(data);

  }



  return (

    <div style={{
      width:
        chatOpen ? "320px" : "60px",
      borderLeft:
        "1px solid #ccc",
      padding: "10px"
    }}>



      <button
        onClick={() =>
          setChatOpen(!chatOpen)
        }
      >
        {chatOpen ? "→" : "←"}
      </button>



      {chatOpen && (

        <div>

          <h3>
            Assistant
          </h3>



          <input
            type="text"
            placeholder="Ask..."
            value={question}
            onChange={(e) =>
              setQuestion(
                e.target.value
              )
            }
          />



          <button
            onClick={handleAsk}
          >
            Ask
          </button>



          {response && (

            <p>
              {response.answer}
            </p>

          )}



          <DecisionsPanel
            decisions={decisions}
          />

        </div>

      )}

    </div>

  );

}

export default ChatPanel;