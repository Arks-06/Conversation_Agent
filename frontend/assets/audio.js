let mediaRecorder;
let audioChunks = [];
let ws;
let audioContext;
let audioQueue = [];
let isPlaying = false;

let pendingChunks = 0;
let isStopping = false;

function connectWebSocket() {
    return new Promise((resolve, reject) => {
        ws = new WebSocket("ws://localhost:8001/ws/chat");
        
        ws.onopen = () => {
            console.log("WebSocket connected to FastAPI!");
            resolve();
        };

        ws.onerror = (error) => {
            console.error("WebSocket connection failed:", error);
            reject(error);
        };
        
        ws.onmessage = async (event) => {
            const payload = JSON.parse(event.data);
            if (payload.event === "audio_chunk") {
                audioQueue.push(payload.data);
                if (!isPlaying) {
                    playNextAudio();
                }
            } else if (payload.event === "bot_finished") {
                const resetBtn = document.getElementById('reset-status-btn');
                if (resetBtn) resetBtn.click();
            }
        };
    });
}

window.startRecording = async function() {
    try {
        if (!ws || ws.readyState !== WebSocket.OPEN) {
            await connectWebSocket(); 
        }
        
        isStopping = false;
        pendingChunks = 0;
        
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        mediaRecorder = new MediaRecorder(stream, { mimeType: 'audio/webm' });
        audioChunks = [];

        mediaRecorder.ondataavailable = async (event) => {
            if (event.data.size > 0 && ws.readyState === WebSocket.OPEN) {
                pendingChunks++; 
                
                const base64Data = await blobToBase64(event.data);
                ws.send(JSON.stringify({
                    event: "audio_chunk",
                    data: base64Data.split(',')[1]
                }));
                
                pendingChunks--; 
                
               
                checkAndSendStop();
            }
        };

        mediaRecorder.start(250);
    } catch (err) {
        console.error("Failed to start recording pipeline:", err);
    }
};

function checkAndSendStop() {
    if (isStopping && pendingChunks === 0) {
        if (ws && ws.readyState === WebSocket.OPEN) {
            ws.send(JSON.stringify({ event: "stop_speaking" }));
        }
        isStopping = false; 
    }
}

window.stopRecording = function() {
    if (mediaRecorder && mediaRecorder.state !== "inactive") {
        isStopping = true; 
        
        
        mediaRecorder.onstop = () => {
           
            mediaRecorder.stream.getTracks().forEach(track => track.stop());
            
            checkAndSendStop();
        };

        mediaRecorder.stop();
    }
};

function blobToBase64(blob) {
    return new Promise((resolve) => {
        const reader = new FileReader();
        reader.onloadend = () => resolve(reader.result);
        reader.readAsDataURL(blob);
    });
}

async function playNextAudio() {
    if (audioQueue.length === 0) {
        isPlaying = false;
        return;
    }
    isPlaying = true;
    if (!audioContext) audioContext = new (window.AudioContext || window.webkitAudioContext)();
    
    const base64Chunk = audioQueue.shift();
    const binaryStr = atob(base64Chunk);
    const len = binaryStr.length;
    const bytes = new Uint8Array(len);
    for (let i = 0; i < len; i++) {
        bytes[i] = binaryStr.charCodeAt(i);
    }
    
    const audioBuffer = await audioContext.decodeAudioData(bytes.buffer);
    const source = audioContext.createBufferSource();
    source.buffer = audioBuffer;
    source.connect(audioContext.destination);
    source.onended = playNextAudio;
    source.start(0);
}