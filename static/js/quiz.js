// CBT Mock Test Runner & Timer Engine

document.addEventListener('DOMContentLoaded', function () {
  const quizForm = document.getElementById('quizForm');
  if (!quizForm) return;

  const totalQuestions = parseInt(quizForm.getAttribute('data-total-questions'), 10) || 10;
  const durationMinutes = parseInt(quizForm.getAttribute('data-duration-minutes'), 10) || 15;
  let remainingSeconds = durationMinutes * 60;
  let timeElapsedSeconds = 0;
  let currentIndex = 1;

  const timerDisplay = document.getElementById('timerDisplay');
  const timeTakenInput = document.getElementById('timeTakenInput');
  const questionCards = document.querySelectorAll('.question-card');
  const paletteBtns = document.querySelectorAll('.palette-btn');
  const btnPrev = document.getElementById('btnPrev');
  const btnNext = document.getElementById('btnNext');
  const answeredCountEl = document.getElementById('answeredCount');

  // Format MM:SS
  function formatTime(secs) {
    const m = Math.floor(secs / 60);
    const s = secs % 60;
    return `${m < 10 ? '0' : ''}${m}:${s < 10 ? '0' : ''}${s}`;
  }

  // Update timer every second
  const timerInterval = setInterval(function () {
    remainingSeconds--;
    timeElapsedSeconds++;
    timeTakenInput.value = timeElapsedSeconds;

    if (timerDisplay) {
      timerDisplay.textContent = formatTime(remainingSeconds);
      if (remainingSeconds <= 120) {
        timerDisplay.parentElement.classList.add('bg-danger', 'text-white');
      }
    }

    if (remainingSeconds <= 0) {
      clearInterval(timerInterval);
      alert('Time expired! Submitting test automatically...');
      quizForm.submit();
    }
  }, 1000);

  // Show question by 1-based index
  function showQuestion(index) {
    currentIndex = index;
    questionCards.forEach(function (card) {
      const qIndex = parseInt(card.getAttribute('data-index'), 10);
      if (qIndex === index) {
        card.classList.remove('d-none');
      } else {
        card.classList.add('d-none');
      }
    });

    paletteBtns.forEach(function (btn) {
      const bIndex = parseInt(btn.getAttribute('data-target-index'), 10);
      if (bIndex === index) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });

    if (btnPrev) btnPrev.disabled = (index === 1);
    if (btnNext) btnNext.textContent = (index === totalQuestions) ? 'Review & Submit' : 'Next Question';
  }

  // Track answers and update palette
  function updateAnsweredCount() {
    let count = 0;
    questionCards.forEach(function (card) {
      const radios = card.querySelectorAll('input[type="radio"]');
      const qIndex = card.getAttribute('data-index');
      let isAnswered = false;
      radios.forEach(function (r) {
        if (r.checked) isAnswered = true;
      });

      const pBtn = document.querySelector(`.palette-btn[data-target-index="${qIndex}"]`);
      if (isAnswered) {
        count++;
        if (pBtn) pBtn.classList.add('answered');
      }
    });
    if (answeredCountEl) answeredCountEl.textContent = count;
  }

  // Listen to option clicks
  quizForm.addEventListener('change', function (e) {
    if (e.target.matches('input[type="radio"]')) {
      updateAnsweredCount();
    }
  });

  // Next & Prev button listeners
  if (btnNext) {
    btnNext.addEventListener('click', function () {
      if (currentIndex < totalQuestions) {
        showQuestion(currentIndex + 1);
      } else {
        const confirmModal = new bootstrap.Modal(document.getElementById('submitConfirmModal'));
        confirmModal.show();
      }
    });
  }

  if (btnPrev) {
    btnPrev.addEventListener('click', function () {
      if (currentIndex > 1) {
        showQuestion(currentIndex - 1);
      }
    });
  }

  // Palette button direct jump
  paletteBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const targetIdx = parseInt(this.getAttribute('data-target-index'), 10);
      showQuestion(targetIdx);
    });
  });

  // Init first question
  showQuestion(1);
  updateAnsweredCount();
});
