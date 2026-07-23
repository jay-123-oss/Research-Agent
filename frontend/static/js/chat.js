/* ==========================================
   AI Newspaper Agent
   Chat Frontend
========================================== */


document.addEventListener(
    "DOMContentLoaded",
    () => {

        initializeChat();

    }
);



// ==========================================
// Initialize
// ==========================================

function initializeChat(){


    const sendBtn =
        document.getElementById(
            "sendBtn"
        );


    const input =
        document.getElementById(
            "messageInput"
        );


    if(sendBtn){

        sendBtn.addEventListener(
            "click",
            sendMessage
        );

    }


    if(input){

        input.addEventListener(
            "keydown",
            function(event){


                if(
                    event.key === "Enter" &&
                    !event.shiftKey
                ){

                    event.preventDefault();

                    sendMessage();

                }


            }
        );

    }


}





// ==========================================
// Send Message
// ==========================================


async function sendMessage(){


    const input =
        document.getElementById(
            "messageInput"
        );


    const message =
        input.value.trim();



    if(!message)
        return;



    input.value = "";



    addMessage(
        message,
        "user"
    );



    showTyping();



    const sessionId =
        getSessionId();



    try{


        await streamChat(
            message,
            sessionId
        );


    }
    catch(error){


        addMessage(
            "❌ Error: " + error.message,
            "ai"
        );


        console.error(
            error
        );


    }
    finally{


        hideTyping();

    }


}





// ==========================================
// API Streaming
// ==========================================


async function streamChat(
    message,
    sessionId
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
                    message

                })

            }
        );



    if(!response.ok){


        throw new Error(
            "Server Error : "
            +
            response.status
        );


    }



    if(!response.body){


        throw new Error(
            "Streaming not supported"
        );


    }



    const reader =
        response.body.getReader();



    const decoder =
        new TextDecoder(
            "utf-8"
        );



    let aiResponse = "";



    const aiBox =
        addMessage(
            "",
            "ai"
        );



    while(true){


        const result =
            await reader.read();



        if(result.done)
            break;



        const text =
            decoder.decode(
                result.value,
                {
                    stream:true
                }
            );



        aiResponse += text;



        aiBox.innerHTML =
            formatMessage(
                aiResponse
            );



        scrollToBottom();


    }


}





// ==========================================
// Add Message
// ==========================================


function addMessage(
    text,
    sender
){


    const messages =
        document.getElementById(
            "messages"
        );



    const wrapper =
        document.createElement(
            "div"
        );



    wrapper.className =
        "chat-message "
        +
        sender;



    const avatar =
        document.createElement(
            "div"
        );



    avatar.className =
        "avatar "
        +
        (
            sender === "user"
            ?
            "user-avatar"
            :
            "ai-avatar"
        );



    avatar.innerHTML =
        sender === "user"
        ?
        "👤"
        :
        "🤖";



    const content =
        document.createElement(
            "div"
        );



    content.className =
        "message-content";



    content.innerHTML =
        formatMessage(
            text
        );



    if(sender==="user"){


        wrapper.appendChild(
            content
        );


        wrapper.appendChild(
            avatar
        );


    }
    else{


        wrapper.appendChild(
            avatar
        );


        wrapper.appendChild(
            content
        );


    }



    messages.appendChild(
        wrapper
    );



    scrollToBottom();



    return content;


}





// ==========================================
// Markdown Formatter
// ==========================================


function formatMessage(
    text
){


    if(!text)
        return "";



    return text
        .replace(
            /&/g,
            "&amp;"
        )
        .replace(
            /</g,
            "&lt;"
        )
        .replace(
            />/g,
            "&gt;"
        )
        .replace(
            /\n/g,
            "<br>"
        )
        .replace(
            /\*\*(.*?)\*\*/g,
            "<b>$1</b>"
        );


}





// ==========================================
// Scroll
// ==========================================


function scrollToBottom(){


    const container =
        document.getElementById(
            "chatContainer"
        );


    if(container){


        container.scrollTop =
            container.scrollHeight;


    }


}





// ==========================================
// Typing Indicator
// ==========================================


function showTyping(){


    const typing =
        document.getElementById(
            "typingIndicator"
        );


    if(typing){

        typing.style.display =
            "block";

    }


}



function hideTyping(){


    const typing =
        document.getElementById(
            "typingIndicator"
        );


    if(typing){

        typing.style.display =
            "none";

    }


}





// ==========================================
// Session Management
// ==========================================


function getSessionId(){


    let sessionId =
        localStorage.getItem(
            "session_id"
        );



    if(!sessionId){


        sessionId =
            crypto.randomUUID();



        localStorage.setItem(
            "session_id",
            sessionId
        );


    }



    return sessionId;


}