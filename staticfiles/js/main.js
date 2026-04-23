// Community Skill Exchange Platform – Main JS

document.addEventListener('DOMContentLoaded', () => {

  // Auto-dismiss alerts after 4 seconds
  document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity .5s';
      alert.style.opacity = '0';
      setTimeout(() => alert.remove(), 500);
    }, 4000);
  });

  // Scroll chat to bottom
  const chatMessages = document.querySelector('.chat-messages');
  if (chatMessages) {
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }

  // Confirm delete actions
  document.querySelectorAll('[data-confirm]').forEach(el => {
    el.addEventListener('click', e => {
      if (!confirm(el.dataset.confirm)) e.preventDefault();
    });
  });

  // Star rating UI
  document.querySelectorAll('.star-rating-input').forEach(container => {
    const stars = container.querySelectorAll('label');
    stars.forEach(star => {
      star.addEventListener('mouseover', () => {
        stars.forEach(s => s.classList.remove('hovered'));
        let el = star;
        while (el) { el.classList.add('hovered'); el = el.previousElementSibling; }
      });
      container.addEventListener('mouseleave', () => {
        stars.forEach(s => s.classList.remove('hovered'));
      });
    });
  });

});
