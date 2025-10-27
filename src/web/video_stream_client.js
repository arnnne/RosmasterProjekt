const video = document.getElementById("videoElement");
const socket = new WebSocket("ws://192.1689.0.111:5004");

socket.binaryType = "arraybuffer"; // Wichtig für bin. Datenübertragung

socket.onmessage = function(event) {
	const blob = new Blob([event.data], {type: "video/mp2t"}); // MPEG-TS-Format
	video.src = URL.createObjectURL(blob);
	video.play();
};
