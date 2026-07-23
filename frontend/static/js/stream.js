/* ==========================================
   AI Newspaper Agent
   stream.js

   Handles:
   - SSE Streaming
   - Agent Events
   - Tool Events
========================================== */


async function startStreaming(
    message,
    sessionId,
    messageBox
){

    const response =
        await fetch(
            "/api/chat/stream",
            {

                method:"POST",

                headers:{

                    "Content-Type":
                    "application/json"

                },

                body:JSON.stringify({

                    session_id:
                    sessionId,

                    message:
                    message,

                    stream:true

                })

            }
        );


    if(!response.ok){

        throw new Error(
            "Streaming connection failed"
        );

    }



    const reader =
        response.body.getReader();


    const decoder =
        new TextDecoder();



    let buffer = "";



    while(true){


        const {
            done,
            value
        } =
        await reader.read();



        if(done)
            break;



        buffer += decoder.decode(
            value,
            {
                stream:true
            }
        );



        const events =
            buffer.split(
                "\n\n"
            );



        buffer =
            events.pop();



        for(
            const event of events
        ){

            handleStreamEvent(
                event,
                messageBox
            );

        }

    }

}





// =====================================
// Handle SSE Events
// =====================================


function handleStreamEvent(
    event,
    messageBox
){


    if(
        !event.startsWith(
            "data:"
        )
    ){

        return;

    }



    const data =
        event.replace(
            "data:",
            ""
        ).trim();



    if(!data)
        return;



    let payload;



    try{


        payload =
        JSON.parse(
            data
        );


    }
    catch{


        payload = {

            type:"token",

            content:data

        };

    }




    switch(
        payload.type
    ){


        // -----------------------
        // Token Stream
        // -----------------------

        case "token":


            messageBox.innerHTML +=
                payload.content;


            scrollToBottom();


            break;




        // -----------------------
        // Tool Start
        // -----------------------

        case "tool_start":


            showToolStatus(
                payload.tool,
                "running"
            );


            break;




        // -----------------------
        // Tool End
        // -----------------------

        case "tool_end":


            showToolStatus(
                payload.tool,
                "completed"
            );


            break;




        // -----------------------
        // Final
        // -----------------------

        case "done":


            removeToolStatus();


            break;




        // -----------------------
        // Error
        // -----------------------

        case "error":


            messageBox.innerHTML +=
            `
            <div class="error-message">
            ${payload.message}
            </div>
            `;


            break;


    }

}





// =====================================
// Tool Status UI
// =====================================


function showToolStatus(
    tool,
    status
){


    let container =
        document.getElementById(
            "toolStatus"
        );



    if(!container){


        container =
        document.createElement(
            "div"
        );


        container.id =
            "toolStatus";


        document
        .getElementById(
            "messages"
        )
        .appendChild(
            container
        );


    }



    container.innerHTML = `

    <div class="tool-event ${status}">

        <span class="tool-icon">
            🔍
        </span>

        <span>
            ${tool}
            ${
              status === "running"
              ?
              " searching..."
              :
              " completed"
            }
        </span>

    </div>

    `;


}




function removeToolStatus(){

    const element =
        document.getElementById(
            "toolStatus"
        );


    if(element){

        element.remove();

    }

}



// Export

window.startStreaming =
    startStreaming;