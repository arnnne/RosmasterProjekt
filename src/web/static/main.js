let autoToggled = false;

function keyPressHandler(event) {
    event.preventDefault();
    switch (event.key) {
        case 'ArrowUp':
            moveForward();
            break;
        case 'ArrowLeft':
            rotateLeft();
            break;
        case 'ArrowRight':
            rotateRight();
            break;
        default:
            break;
    }
}

function keyLeaveHandler(event){
    event.preventDefault();
    moveStop();
}

function switchToggleHandler(event){
    event.preventDefault();
    changePics();
    if (!autoToggled) moveForward();
    else if (autoToggled) moveStop();
    autoToggled = !autoToggled;
}

function moveForwardHandler(event){
    event.preventDefault();
    moveForward();
}

function moveRightHandler(event){
    event.preventDefault();
    moveRight();
}

function moveLeftHandler(event){
    event.preventDefault();
    moveLeft();
}

function moveStopHandler(event){
    event.preventDefault();
    moveStop();
}

function rotateRightHandler(event){
    event.preventDefault();
    rotateRight();
}

function rotateLeftHandler(event){
    event.preventDefault();
    rotateLeft();
}

function rotateStopHandler(event){
    event.preventDefault();
    rotateStop();
}

function setSpeedHandler(event){
    event.preventDefault();
    setSpeed();
}

async function moveLeft() {
    const url = '/api/drive'; // API-URL
    console.log("called moveL")
    try {
        const response = await fetch(url, {
            method: "POST",
            body: {"data" : 1}
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function moveRight() {
    const url = '/api/drive'; // API-URL
    console.log("called moveR")
    try {
        const response = await fetch(url, {
            method: "POST",
            body: {"data" : 1}
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function moveForward() {
    const url = '/api/drive'; // API-URL
    console.log("called moveFwd");
    try {
        const response = await fetch(url, {
            method: "POST",
            body: {"data" : 1}
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function moveStop() {
    const url ='/api/stop'; //API-URL
    console.log("called moveStp");
    try{
        const response =await fetch(url, {
            method: "POST",
            body: {"data" : 1}
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function rotateLeft() {
    const url = '/api/rotate'; // API-URL
    console.log("called rotateLeft")
    try {
        const response = await fetch(url, {
            method: "POST",
            headers: {'content-type': 'application/json'},
            body: JSON.stringify({"direction" : -1})
            
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function rotateRight() {
    const url = '/api/rotate'; // API-URL
    console.log("called rotateRight")
    try {
        const response = await fetch(url, {
            method: "POST",
            headers: {'content-type': 'application/json'},
            body: JSON.stringify({"direction" : 1})
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function rotateStop() {
    const url = '/api/rotate'; // API-URL
    console.log("called rotateStop")
    try {
        const response = await fetch(url, {
            method: "POST",
            headers: {'content-type': 'application/json'},
            body: JSON.stringify({"direction" : 0})
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
}

async function setSpeed() {
    const url = '/api/speed'; //API-URL
    console.log("called setSpeed")
    try {
        const response = await fetch(url, {
            method: "POST",
            body: {"data" : 1}
        })
        const status = await response.status;
        console.log(status);
        return status;
    } catch(error) {
        console.log(error)
    }
    
}

async function getCurrentSpeed() {
    const url = '/api/speed'; //API-URL
    console.log("called getSpeed");
    try {
        const response = await fetch(url);
        const text = await response.text();
        return `${text}`;
    } catch(error) {
        document.getElementById("speed").placeholder = 'z.B. 50';
    }
}
getCurrentSpeed().then(text => {
    document.getElementById("speed").placeholder = text;
})

function changePics() {
        //Auto, Bilder sollen nicht gezeigt werden
        let images = document.querySelectorAll("img");
        console.log("Anzahl der Bilder:", images.length);
        images.forEach((img) => {
            if (autoToggled === false) img.src = "static/images/blanc.png";
            else if (autoToggled === true) {
                switch (img.id){
                    case "arrUp":
                        img.src = "static/images/arrowUp.svg";
                        break;
                    case "arrLeft":
                        img.src = "static/images/arrowLeft.svg";
                        break;
                    case "arrRight":
                        img.src = "static/images/arrowRight.svg";
                        break;
                    case "arrRotLeft":
                        img.src = "static/images/arrowRotateLeft.svg";
                        break;
                    case "arrRotRight":
                        img.src = "static/images/arrowRotateRight.svg";
                        break;
                }
            }
        });
    
}