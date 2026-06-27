chrome.runtime.onMessage.addListener((request) => {

    if (request.action === "extractText") {

        console.log(document.body.innerText);

        alert("Text extracted successfully!");

    }

});