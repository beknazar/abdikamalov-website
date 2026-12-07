/* Native playback remains available if JavaScript is disabled. */
(() => {
  'use strict';
  const videos = Array.from(document.querySelectorAll('.player video'));
  const icons = {
    play: '<path d="m8 5 11 7-11 7Z" fill="currentColor" stroke="none"/>',
    pause: '<path d="M7 5h4v14H7zm7 0h4v14h-4z" fill="currentColor" stroke="none"/>',
    sound: '<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 8a6 6 0 0 1 0 8m3-11a10 10 0 0 1 0 14"/>',
    mute: '<path d="M4 9h4l5-4v14l-5-4H4zM17 9l5 6m0-6-5 6"/>',
    fullscreen: '<path d="M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5"/>',
    exit: '<path d="M4 9h5V4m6 0v5h5M9 20v-5H4m11 5v-5h5"/>'
  };
  const icon = name => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="square" aria-hidden="true" focusable="false">' + icons[name] + '</svg>';
  const time = value => {
    const seconds = Math.max(0, Math.floor(Number.isFinite(value) ? value : 0));
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor(seconds % 3600 / 60);
    return (hours ? hours + ':' + String(minutes).padStart(2, '0') : minutes) + ':' + String(seconds % 60).padStart(2, '0');
  };
  const spokenTime = value => {
    const seconds = Math.max(0, Math.floor(Number.isFinite(value) ? value : 0));
    return Math.floor(seconds / 60) + ' minutes ' + seconds % 60 + ' seconds';
  };

  videos.forEach((video, index) => {
    const player = video.closest('.player');
    const title = video.getAttribute('aria-label') || 'Recording';
    const controls = document.createElement('div');
    controls.className = 'player-controls';
    controls.innerHTML = '<button class="player-button play-toggle" type="button" aria-label="Play">' + icon('play') + '</button>' +
      '<span class="player-time" aria-hidden="true">0:00 <span>/ <span class="duration">' + time(Number(video.dataset.duration)) + '</span></span></span>' +
      '<label class="seek-label"><span class="sr-only">Playback position</span><input class="seek" type="range" min="0" max="100" step="0.1" value="0" disabled aria-valuetext="0 minutes 0 seconds"></label>' +
      '<button class="player-button mute-toggle" type="button" aria-label="Mute">' + icon('sound') + '</button>' +
      '<label class="volume-label"><span class="sr-only">Volume</span><input class="volume" type="range" min="0" max="1" step="0.05" value="1" aria-valuetext="100 percent"></label>' +
      '<button class="player-button fullscreen-toggle" type="button" aria-label="Enter fullscreen">' + icon('fullscreen') + '</button>';
    const overlay = document.createElement('button');
    overlay.type = 'button';
    overlay.className = 'player-start';
    overlay.setAttribute('aria-label', 'Play ' + title);
    overlay.innerHTML = icon('play') + '<span>Play recording</span>';
    const message = document.createElement('div');
    message.className = 'player-message';
    message.hidden = true;
    message.innerHTML = '<p role="status"></p><button type="button" class="retry" hidden>Try again</button>';
    const frame = document.createElement('div');
    frame.className = 'player-frame';
    player.insertBefore(frame, video);
    frame.append(video, overlay);
    player.append(controls, message);

    const play = controls.querySelector('.play-toggle');
    const seek = controls.querySelector('.seek');
    const timeLabel = controls.querySelector('.player-time');
    const mute = controls.querySelector('.mute-toggle');
    const volume = controls.querySelector('.volume');
    const fullscreen = controls.querySelector('.fullscreen-toggle');
    const status = message.querySelector('p');
    const retry = message.querySelector('.retry');
    const playerId = 'player-' + index;
    video.id = playerId;
    [play, seek, mute, volume, fullscreen, overlay].forEach(control => control.setAttribute('aria-controls', playerId));
    controls.setAttribute('role', 'group');
    controls.setAttribute('aria-label', title + ' playback controls');
    let failed = false;
    let seeking = false;
    let lastVolume = 1;
    let pendingJump = null;

    function clearMessage() {
      if (failed) return;
      message.hidden = true;
      status.textContent = '';
      retry.hidden = true;
    }
    function showError() {
      failed = true;
      video.pause();
      syncPlayback();
      message.hidden = false;
      retry.hidden = false;
      status.textContent = 'This recording could not load. Check your connection and try again.';
    }
    function syncPlayback() {
      const playing = !video.paused && !video.ended;
      play.setAttribute('aria-label', playing ? 'Pause' : 'Play');
      play.innerHTML = icon(playing ? 'pause' : 'play');
      overlay.hidden = playing || failed;
      player.classList.toggle('is-playing', playing);
    }
    function syncTime() {
      const duration = Number.isFinite(video.duration) ? video.duration : Number(video.dataset.duration) || 0;
      const current = video.currentTime || 0;
      timeLabel.innerHTML = time(current) + ' <span>/ <span class="duration">' + time(duration) + '</span></span>';
      seek.disabled = !Number.isFinite(video.duration) || video.duration <= 0;
      seek.max = duration || 100;
      if (!seeking) seek.value = current;
      seek.setAttribute('aria-valuetext', spokenTime(Number(seek.value)) + ' of ' + spokenTime(duration));
      seek.style.setProperty('--progress', (duration ? current / duration * 100 : 0) + '%');
    }
    function applyPendingJump() {
      if (pendingJump === null || video.readyState < 1 || !Number.isFinite(video.duration)) return;
      video.currentTime = Math.max(0, Math.min(video.duration, pendingJump));
      pendingJump = null;
      seeking = false;
      syncTime();
    }
    async function startPlayback() {
      if (failed) {
        failed = false;
        clearMessage();
        video.load();
      }
      try {
        applyPendingJump();
        // Call play during the click, before waiting for metadata or a seek.
        await video.play();
      } catch (error) {
        if (error.name === 'AbortError') return;
        if (video.error) showError();
        else {
          message.hidden = false;
          retry.hidden = false;
          status.textContent = 'Playback did not start. Select Play to try again.';
        }
      }
    }
    function togglePlay() {
      if (!video.paused && !video.ended) video.pause();
      else startPlayback();
    }
    function syncVolume() {
      const muted = video.muted || video.volume === 0;
      mute.setAttribute('aria-label', muted ? 'Unmute' : 'Mute');
      mute.innerHTML = icon(muted ? 'mute' : 'sound');
      volume.value = video.muted ? 0 : video.volume;
      volume.setAttribute('aria-valuetext', Math.round(Number(volume.value) * 100) + ' percent');
    }
    play.addEventListener('click', togglePlay);
    overlay.addEventListener('click', () => {
      play.focus({preventScroll: true});
      togglePlay();
    });
    video.addEventListener('click', togglePlay);
    retry.addEventListener('click', () => {
      failed = false;
      clearMessage();
      video.load();
      togglePlay();
    });
    const recording = player.closest('.recording');
    if (recording) recording.querySelectorAll('.recording-jump[data-start]').forEach(button => {
      const start = Number(button.dataset.start);
      if (!button.dataset.start.trim() || !Number.isFinite(start) || start < 0) return;
      button.setAttribute('aria-controls', playerId);
      button.classList.add('is-ready');
      button.hidden = false;
      button.addEventListener('click', () => {
        pendingJump = start;
        startPlayback();
      });
    });
    video.addEventListener('play', () => {
      videos.forEach(other => { if (other !== video) other.pause(); });
      syncPlayback();
    });
    ['pause', 'ended'].forEach(event => video.addEventListener(event, () => {
      syncPlayback();
      clearMessage();
    }));
    ['loadedmetadata', 'durationchange'].forEach(event => video.addEventListener(event, () => {
      applyPendingJump();
      syncTime();
    }));
    video.addEventListener('timeupdate', syncTime);
    ['playing', 'canplay', 'seeked'].forEach(event => video.addEventListener(event, clearMessage));
    video.addEventListener('waiting', () => {
      if (failed || video.paused) return;
      message.hidden = false;
      status.textContent = 'Loading recording…';
    });
    video.addEventListener('error', showError);
    video.querySelectorAll('source').forEach(source => source.addEventListener('error', showError));
    video.addEventListener('contextmenu', event => event.preventDefault());
    seek.addEventListener('input', () => {
      seeking = true;
      seek.setAttribute('aria-valuetext', spokenTime(Number(seek.value)) + ' of ' + spokenTime(video.duration));
      if (Number.isFinite(video.duration)) video.currentTime = Number(seek.value);
    });
    seek.addEventListener('change', () => { seeking = false; syncTime(); });
    seek.addEventListener('blur', () => { seeking = false; syncTime(); });
    seek.addEventListener('keydown', event => {
      if (!Number.isFinite(video.duration) || !['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
      event.preventDefault();
      const next = event.key === 'Home' ? 0 : event.key === 'End' ? video.duration :
        video.currentTime + (event.key === 'ArrowRight' ? 5 : -5);
      seeking = false;
      video.currentTime = Math.max(0, Math.min(video.duration, next));
      syncTime();
    });
    mute.addEventListener('click', () => {
      if (video.muted || video.volume === 0) {
        video.muted = false;
        if (video.volume === 0) video.volume = lastVolume;
      } else video.muted = true;
    });
    volume.addEventListener('input', () => {
      video.volume = Number(volume.value);
      video.muted = video.volume === 0;
      if (video.volume > 0) lastVolume = video.volume;
    });
    video.addEventListener('volumechange', syncVolume);
    const fullscreenSupported = Boolean(player.requestFullscreen || player.webkitRequestFullscreen || video.webkitEnterFullscreen);
    fullscreen.hidden = !fullscreenSupported;
    fullscreen.addEventListener('click', async () => {
      try {
        if (document.fullscreenElement || document.webkitFullscreenElement) {
          if (document.exitFullscreen) await document.exitFullscreen();
          else document.webkitExitFullscreen();
        } else if (player.requestFullscreen) await player.requestFullscreen();
        else if (player.webkitRequestFullscreen) player.webkitRequestFullscreen();
        else if (video.webkitEnterFullscreen) video.webkitEnterFullscreen();
      } catch (error) {
        message.hidden = false;
        status.textContent = 'Fullscreen is unavailable in this browser.';
      }
    });
    function syncFullscreen() {
      const active = document.fullscreenElement === player || document.webkitFullscreenElement === player;
      fullscreen.setAttribute('aria-label', active ? 'Exit fullscreen' : 'Enter fullscreen');
      fullscreen.innerHTML = icon(active ? 'exit' : 'fullscreen');
    }
    document.addEventListener('fullscreenchange', syncFullscreen);
    document.addEventListener('webkitfullscreenchange', syncFullscreen);
    video.controls = false;
    player.classList.add('is-enhanced');
    syncPlayback();
    syncTime();
    syncVolume();
  });

  const filters = document.querySelector('.filters');
  const buttons = Array.from(document.querySelectorAll('[data-filter]'));
  const recordings = Array.from(document.querySelectorAll('.recording'));
  const count = document.getElementById('archive-count');
  function filter(category) {
    let visible = 0;
    recordings.forEach(recording => {
      const show = category === 'all' || recording.dataset.category === category;
      recording.hidden = !show;
      if (show) visible++;
      else recording.querySelectorAll('video').forEach(video => video.pause());
    });
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === category)));
    count.textContent = visible + (visible === 1 ? ' recording' : ' recordings');
  }
  buttons.forEach(button => button.addEventListener('click', () => filter(button.dataset.filter)));
  if (filters) filters.hidden = false;
  function revealHash() {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (error) { return; }
    const recording = recordings.find(item => item.id === id);
    if (recording && recording.hidden) {
      filter('all');
      recording.scrollIntoView({block: 'start'});
    }
  }
  window.addEventListener('hashchange', revealHash);
  revealHash();
})();
