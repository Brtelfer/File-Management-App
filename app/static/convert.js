// 1. Handle UI Toggling (so only one button is active per group)
document.querySelectorAll('.conversion-grid').forEach(grid => {
    grid.addEventListener('click', (e) => {
        const btn = e.target.closest('.conv-option');
        if (!btn) return;
        grid.querySelectorAll('.conv-option').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
    });
});

// 2. File Conversion (First Convert Button)
// Source: https://codepen.io/alipalvane/pen/ExRjJWo

const convertBtn = document.getElementById('convertBtn');
const btnRingConvert = document.querySelectorAll('.btn-ring-convert');
const convSuccess = document.querySelector('#conversion-success-popup');
const convFailure = document.querySelector('#conversion-failure-popup');

convertBtn?.addEventListener('click', async () => {

    const fileInput = document.getElementById('fileInput');
    if (!fileInput.files.length) return;

    btnRingConvert.forEach(el => el.style.display = 'block');
    convertBtn.disabled = true;
    convertBtn.value = 'disabled';

    const form = new FormData();
    form.append('conversion_type', document.querySelector('#conversionGrid .active').dataset.type);
    form.append('file', fileInput.files[0]);
    form.append('notes', document.getElementById('notes').value);

    const res = await fetch('/convert', { method: 'POST', body: form });
    const data = await res.json();

    if (data.ok) {
        btnRingConvert.forEach(el => el.style.display = 'none');
        convertBtn.disabled = false;

        // Source: https://codepen.io/xDAVIDBECKER24x/pen/wvYVvYO
        convSuccess.classList.add('animate-popup');
        setTimeout(() => { convSuccess.classList.remove('animate-popup'); location.reload(); }, 5000);
      
    } else {
        convFailure.classList.add('animate-popup');
        setTimeout(() => { convFailure.classList.remove('animate-popup'); }, 5000);
        btnRingConvert.forEach(el => el.style.display = 'none');
        convertBtn.disabled = false;
    }
});

// 3. URL Conversion (Download Button)
const convertMediaBtn = document.getElementById('convertMediaBtn');
const btnRingMedia = document.querySelectorAll('.btn-ring-media');
const mediaSuccess = document.querySelector('#media-success-popup');
const mediaFailure = document.querySelector('#media-failure-popup');

convertMediaBtn?.addEventListener('click', async () => {

    const url = document.getElementById('mediaUrl').value.trim();
    if (!url) return;

    btnRingMedia.forEach(el => el.style.display = 'block');
    convertMediaBtn.disabled = true;

    const form = new FormData();
    form.append('conversion_type', document.querySelector('#mediaGrid .active').dataset.type);
    form.append('media_url', url);
    form.append('media_notes', document.getElementById('notes_media').value);

    const res = await fetch('/convert', { method: 'POST', body: form });
    const data = await res.json();

    if (data.ok) {
        btnRingMedia.forEach(el => el.style.display = 'none');
        convertMediaBtn.disabled = false;

        // Source: https://codepen.io/xDAVIDBECKER24x/pen/wvYVvYO
        mediaSuccess.classList.add('animate-popup');
        setTimeout(() => { mediaSuccess.classList.remove('animate-popup'); location.reload(); }, 5000);

    } else {
        mediaFailure.classList.add('animate-popup');
        setTimeout(() => { mediaFailure.classList.remove('animate-popup'); }, 5000);
        btnRingMedia.forEach(el => el.style.display = 'none');
        convertMediaBtn.disabled = false;
    }
});


// 4. Reset Button
document.getElementById('resetBtn')?.addEventListener("click", () => {
    document.getElementById('fileInput').value = "";
    document.getElementById('mediaUrl').value = "";
    document.getElementById('notes').value = "";
    document.getElementById('notes_media').value = "";
});

// 5. Delete Button
document.addEventListener("click", (e) => {
  const target = e.target;

    if (target.closest("#deleteBtn")) {
        const btn = target.closest("#deleteBtn");
        const id = btn.dataset.id;

        fetch(`/delete/${id}`, { method: "DELETE" }).then(() => {
        document.getElementById(`row-${id}`)?.remove();
        });
        return;
    }
    });

// Music detection button
document.querySelectorAll('.musicDetectorBtn').forEach(button => {
    const btnRingConvert = button.querySelectorAll('.btn-ring-convert');
    const id = button.dataset.id;

    function detect() {
        button.disabled = true;
        btnRingConvert.forEach(el => el.style.display = 'block');
    }
    
    function send() {
        fetch(`/detect_song/${id}`, { method: "POST" })
            .then(res => res.json())
            .then(data => {
                document.querySelector("#songDisplay").textContent = `Song: ${data.song}`;
                btnRingConvert.forEach(el => el.style.display = 'none');
                button.disabled = false;
            });
    }

    button.addEventListener('click', () => {
        detect();
        send();
    });
});