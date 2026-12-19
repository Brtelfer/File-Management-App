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
document.getElementById('convertBtn')?.addEventListener('click', async () => {
    const fileInput = document.getElementById('fileInput');
    if (!fileInput.files.length) return;

    const form = new FormData();
    form.append('conversion_type', document.querySelector('#conversionGrid .active').dataset.type);
    form.append('file', fileInput.files[0]);
    form.append('notes', document.getElementById('notes').value);

    const res = await fetch('/convert', { method: 'POST', body: form });
    const data = await res.json();

    if (data.ok) {
        alert("Conversion successful!");
        location.reload();
    } else {
        alert("Error: " + (data.error || "Conversion failed"));
    }
});

// 3. URL Conversion (Download Button)
document.getElementById('convertMediaBtn')?.addEventListener('click', async () => {
    const url = document.getElementById('mediaUrl').value.trim();
    if (!url) return;

    const form = new FormData();
    form.append('conversion_type', document.querySelector('#mediaGrid .active').dataset.type);
    form.append('media_url', url);
    form.append('media_notes', document.getElementById('notes_media').value);

    const res = await fetch('/convert', { method: 'POST', body: form });
    const data = await res.json();

    if (data.ok) {
        alert("Conversion successful!");
        location.reload();
    } else {
        alert("Error: " + (data.error || "Conversion failed"));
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
document.getElementById("mediaTable").addEventListener("click", (e) => {
  const btn = e.target.closest("#deleteBtn");
  if (!btn) return;

  const id = btn.dataset.id;
  if (!confirm("Delete this row?")) return;

  fetch(`/delete/${id}`, { method: "DELETE" }).then(() => {
    document.getElementById(`row-${id}`).remove();
  });
});

// updating notes
document.getElementById("mediaTable").addEventListener("click", (e) => {
  const btn = e.target.closest("#editNotesBtn");
  if (!btn) return;

  const id = btn.dataset.id;
  const notes_input = prompt("Enter new notes:");

  fetch(`/update_notes/${id}`, {method: "PUT", headers:{'Content-Type': 'application/json'}, body: JSON.stringify({ notes: notes_input }) }).then(() => {
    document.getElementById(`notes_row-${id}`).textContent = notes_input;
  });
});

// updating link
document.getElementById("mediaTable").addEventListener("click", (e) => {
  const btn = e.target.closest("#editLinkBtn");
  if (!btn) return;

  const id = btn.dataset.id;
  const link_input = prompt("Enter new link:");

  fetch(`/update_link/${id}`, {method: "PUT", headers:{'Content-Type': 'application/json'}, body: JSON.stringify({ link: link_input }) }).then(() => {
    document.getElementById(`link_row-${id}`).textContent = link_input;

  });
});