document.addEventListener('DOMContentLoaded', () => {
    const generateBtn = document.getElementById('generate-btn');
    const textInput = document.getElementById('text-input');
    const languageSelect = document.getElementById('language-type');
    const voiceSelect = document.getElementById('voice-type');
    const btnText = generateBtn.querySelector('.btn-text');
    const btnLoader = document.getElementById('btn-loader');
    const audioContainer = document.getElementById('audio-container');
    const audioPlayer = document.getElementById('audio-player');

    generateBtn.addEventListener('click', async () => {
        const text = textInput.value.trim();
        if (!text) {
            alert('Por favor, escribe un texto para generar.');
            return;
        }

        // Set Loading State
        generateBtn.disabled = true;
        btnText.style.opacity = '0';
        btnLoader.style.display = 'block';

        try {
            const response = await fetch('/tts', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ 
                    text: text, 
                    voice: voiceSelect.value,
                    language: languageSelect.value
                })
            });

            if (!response.ok) throw new Error('Error en la generación de voz');

            const blob = await response.blob();
            const url = URL.createObjectURL(blob);
            
            audioPlayer.src = url;
            audioContainer.classList.remove('hidden');
            audioPlayer.play();

        } catch (error) {
            console.error('TTS Error:', error);
            alert('Algo salió mal. Por favor intenta de nuevo.');
        } finally {
            // Reset State
            generateBtn.disabled = false;
            btnText.style.opacity = '1';
            btnLoader.style.display = 'none';
        }
    });
});
