document.addEventListener('DOMContentLoaded', () => {

  function setupToggleGroup(gridId, onChange) {
    const grid = document.getElementById(gridId);
    if (!grid) return;

    const buttons = grid.querySelectorAll('.toggle-btn');

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        if (btn.classList.contains('active')) return;

        buttons.forEach((b) => b.classList.remove('active'));
        
        btn.classList.add('active');

        if (typeof onChange === 'function') {
          onChange(btn.dataset.type);
        }
      });
    });
  }

  setupToggleGroup('conversionGrid', (type) => {
    const fileInput = document.getElementById('fileInput');
    if (fileInput) {
      const accepts = {
        mp3_txt:  '.mp3,audio/mpeg',
        mp4_mp3:  '.mp4,video/mp4',
        pdf_epub: '.pdf,application/pdf',
        heic_png:  '.heic,image/heic',
        webp_png:  '.webp,image/webp',
        avif_png:  '.avif,image/avif',
        m4a_mp3:  '.m4a,audio/m4a',
        flac_mp3:  '.flac,audio/flac',
        mov_mp4: '.mov,video/quicktime',
        mkv_mp4: '.mkv,video/x-matroska',
        webm_mp4: '.webm,video/webm',
      };
      fileInput.setAttribute('accept', accepts[type] || '');
    }
  });

  setupToggleGroup('mediaGrid', (type) => {
    const mediaUrl = document.getElementById('mediaUrl');
    if (mediaUrl) {
      mediaUrl.placeholder = 
        type === 'youtube_to_mp4' ? 'Paste a YouTube URL here' : 
        type === 'twitter_to_mp4' ? 'Paste a Twitter/X URL here' :
        type === 'instagram_to_mp4' ? 'Paste an Instagram URL here' :
        type === 'tiktok_to_mp4' ? 'Paste a TikTok URL here' : 
        type === 'facebook_to_mp4' ? 'Paste a Facebook URL here' :
        type === 'reddit_to_mp4' ? 'Redditor Detected?' :
        '';
    }
  });
  });

// Source: https://www.w3schools.com/howto/howto_js_filter_table.asp

  function myFunction() {
  var input, filter, table, tr, td, i, txtValue;
  input = document.getElementById("searchInput");
  filter = input.value.toUpperCase();
  table = document.getElementById("mediaTable");
  tr = table.getElementsByTagName("tr");
  for (i = 0; i < tr.length; i++) {
    td = tr[i].getElementsByTagName("td")[0];
    if (td) {
      txtValue = td.textContent || td.innerText;
      if (txtValue.toUpperCase().indexOf(filter) > -1) {
        tr[i].style.display = "";
      } else {
        tr[i].style.display = "none";
      }
    }       
  }
}

var tabs = document.querySelectorAll(".toggle-btn");
var panes = document.querySelectorAll(".pane");

tabs.forEach((tab, i) => {
	tab.addEventListener("click", () => {
		tabs.forEach(t => t.classList.remove("selected"));
		tab.classList.add("selected");
	})
})

// Source: https://codepen.io/bblanchon/pen/zBGROZ
// Epic java loop for classes (I hope it works T_t)

document.querySelectorAll('form.form').forEach(form => {
  const slider = form.querySelector('.slider');
  const toggle = form.querySelector('.toggle');
  const input  = form.querySelector('.input');
  const ok     = form.querySelector('.ok');
  
function expand() {
  slider.className = 'expanded';
}

function collapse() {
  slider.className = 'collapsed';
  input.blur();
}
 
input.onblur = function() {
  setTimeout(collapse, 100);
}
  
toggle.onclick = expand;

// Update notes or link on blur dynamically

input.addEventListener("blur", async (e) => {
  const text_input = input.value;
  const id = slider.dataset.id;
  if (!text_input) return;

  if (toggle.id === "editNotesBtn") {
    fetch(`/update_notes/${id}`, {method: "PUT", headers:{'Content-Type': 'application/json'}, body: JSON.stringify({ notes: text_input }) }).then(() => {
      document.getElementById(`notes_row-${id}`).textContent = text_input;
    });

  } else if (toggle.id === "editLinkBtn") {
    fetch(`/update_link/${id}`, {method: "PUT", headers:{'Content-Type': 'application/json'}, body: JSON.stringify({ link: text_input }) }).then(() => {
      document.getElementById(`link_row-${id}`).textContent = text_input;
    });

  }
});

// Copy song text on click
function copyText(e) {
  navigator.clipboard.writeText(e.textContent).then(() => {
    e.innerText = "Copied!";
    setTimeout(() => e.innerText = "", 1000);
  });
}

document.getElementById("songDisplay").onclick = function() { copyText(this) };

});

