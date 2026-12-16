let cropper;
let circleMode = false;

// Initialize the file drop zone
ImageUI.initDropZone(async (files) => {
  const file = files[0];
  const imageElement = document.getElementById('image-to-crop');

  ImageUI.showWorkspace(1);

  const reader = new FileReader();
  reader.onload = (e) => {
    imageElement.src = e.target.result;

    // Destroy existing cropper if re-uploading
    if (cropper) cropper.destroy();

    cropper = new Cropper(imageElement, {
      viewMode: 1,
      dragMode: 'crop',
      aspectRatio: circleMode ? 1 : NaN, // Default to freeform
      autoCropArea: 0.8,
    });
  };
  reader.readAsDataURL(file);
});

function setActive(btn) {
  document.querySelectorAll('.btn-preset').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
}

function setCircle(on) {
  circleMode = on;
  document.getElementById('workspace').classList.toggle('circle-mode', on);
  const opts = document.getElementById('circle-options');
  if (opts) opts.hidden = !on;
}

// CRITICAL: Attach to window so HTML onclick can find it
window.setRatio = function (ratio, btn) {
  setCircle(false);
  if (cropper) cropper.setAspectRatio(ratio);
  setActive(btn);
};

window.setCircleCrop = function (btn) {
  setCircle(true);
  if (cropper) cropper.setAspectRatio(1);
  setActive(btn);
};

function download(blob, name) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 4000);
}

document.getElementById('btn-process').onclick = () => {
  if (!cropper) return;
  const canvas = cropper.getCroppedCanvas({ imageSmoothingQuality: 'high' });
  if (!circleMode) {
    canvas.toBlob((blob) => download(blob, 'cropped-image.png'), 'image/png');
    return;
  }
  // Circle: mask the square crop to a circle. Transparent corners by default,
  // or a solid background colour for sites that don't accept transparency.
  const size = Math.min(canvas.width, canvas.height);
  const out = document.createElement('canvas');
  out.width = out.height = size;
  const ctx = out.getContext('2d');
  const bg = document.getElementById('circle-bg');
  if (bg && bg.value !== 'transparent') {
    ctx.fillStyle = bg.value;
    ctx.fillRect(0, 0, size, size);
  }
  ctx.save();
  ctx.beginPath();
  ctx.arc(size / 2, size / 2, size / 2, 0, Math.PI * 2);
  ctx.closePath();
  ctx.clip();
  ctx.drawImage(canvas, (canvas.width - size) / 2, (canvas.height - size) / 2, size, size, 0, 0, size, size);
  ctx.restore();
  out.toBlob((blob) => download(blob, 'circle-cropped-image.png'), 'image/png');
};
