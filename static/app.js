document.addEventListener('DOMContentLoaded', () => {
    const generateBtn = document.getElementById('generate-btn');
    const textInput = document.getElementById('text-input');
    const voiceSelect = document.getElementById('voice-type');
    const btnText = generateBtn.querySelector('.btn-text');
    const btnLoader = document.getElementById('btn-loader');
    const audioContainer = document.getElementById('audio-container');
    const audioPlayer = document.getElementById('audio-player');
    const audioStatus = document.getElementById('audio-status');

    generateBtn.addEventListener('click', async () => {
        const text = textInput.value.trim();
        const voice = voiceSelect.value;

        if (!text) {
            alert('Por favor, ingresa algún texto para convertir a voz.');
            return;
        }

        // Start loading state
        setLoading(true);
        audioContainer.classList.add('hidden');

        try {
            const response = await fetch('/tts', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text, voice })
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Error en el servidor');
            }

            // Convert response stream to blob
            const audioBlob = await response.blob();
            const audioUrl = URL.createObjectURL(audioBlob);

            // Update player
            audioPlayer.src = audioUrl;
            audioContainer.classList.remove('hidden');
            audioStatus.textContent = 'Audio generado con éxito';
            audioPlayer.play();

        } catch (error) {
            console.error('TTS Error:', error);
            alert(`Error: ${error.message}`);
        } finally {
            setLoading(false);
        }
    });

    function setLoading(isLoading) {
        if (isLoading) {
            generateBtn.disabled = true;
            btnText.style.opacity = '0';
            btnLoader.style.display = 'block';
        } else {
            generateBtn.disabled = false;
            btnText.style.opacity = '1';
            btnLoader.style.display = 'none';
        }
    }
});
