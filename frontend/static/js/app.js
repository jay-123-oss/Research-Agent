/* ==========================================
   AI Newspaper Agent
   app.js
========================================== */


// ================================
// Global App State
// ================================

const AppState = {

    sessionId: null,

    isStreaming: false,

    messages: []

};



// ================================
// DOM Ready
// ================================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        initializeApp();

    }
);



// ================================
// Initialize Application
// ================================

function initializeApp(){

    loadSession();

    setupNewChat();

    console.log(
        "AI Newspaper Agent Started"
    );

}



// ================================
// Session Management
// ================================


function loadSession(){

    const savedSession =
        localStorage.getItem(
            "ai_newspaper_session"
        );


    if(savedSession){

        AppState.sessionId =
            savedSession;

    }

}



function createNewSession(){

    const sessionId =
        crypto.randomUUID();


    AppState.sessionId =
        sessionId;


    localStorage.setItem(
        "ai_newspaper_session",
        sessionId
    );


    return sessionId;

}



function getSessionId(){

    if(!AppState.sessionId){

        return createNewSession();

    }


    return AppState.sessionId;

}



// ================================
// New Chat
// ================================


function setupNewChat(){

    const button =
        document.getElementById(
            "newChatBtn"
        );


    if(button){

        button.addEventListener(
            "click",
            () => {

                clearChat();

            }
        );

    }

}



function clearChat(){

    AppState.messages = [];


    const messages =
        document.getElementById(
            "messages"
        );


    if(messages){

        messages.innerHTML = "";

    }


    localStorage.removeItem(
        "ai_newspaper_session"
    );


    AppState.sessionId = null;


    showWelcome();

}



// ================================
// Welcome Screen
// ================================


function showWelcome(){

    const messages =
        document.getElementById(
            "messages"
        );


    if(messages){

        messages.innerHTML = "";

    }

}



// ================================
// Loading State
// ================================


function showTyping(){

    const typing =
        document.getElementById(
            "typingIndicator"
        );


    if(typing){

        typing.style.display =
            "flex";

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



// ================================
// Utility
// ================================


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



// ================================
// Export Global
// ================================


window.AppState = AppState;

window.getSessionId = getSessionId;

window.showTyping = showTyping;

window.hideTyping = hideTyping;

window.scrollToBottom = scrollToBottom;