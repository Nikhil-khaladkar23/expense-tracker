// main.js — students will add JavaScript here as features are built

// How it works modal functionality
document.addEventListener('DOMContentLoaded', function() {
    const openModalBtn = document.getElementById('openModalBtn');
    const closeModalBtn = document.getElementById('closeModalBtn');
    const modalOverlay = document.getElementById('howItWorksModal');
    const modalVideo = document.getElementById('modalVideo');

    // YouTube video URL (placeholder - replace with actual video ID)
    const videoUrl = 'https://www.youtube.com/embed/dQw4w9WgXcQ?autoplay=1';

    // Open modal
    if (openModalBtn) {
        openModalBtn.addEventListener('click', function(e) {
            e.preventDefault();
            modalOverlay.classList.add('active');
            modalVideo.src = videoUrl;
            document.body.style.overflow = 'hidden';
        });
    }

    // Close modal function
    function closeModal() {
        modalOverlay.classList.remove('active');
        modalVideo.src = '';
        document.body.style.overflow = '';
    }

    // Close on close button click
    if (closeModalBtn) {
        closeModalBtn.addEventListener('click', closeModal);
    }

    // Close on overlay click (outside modal)
    modalOverlay.addEventListener('click', function(e) {
        if (e.target === modalOverlay) {
            closeModal();
        }
    });

    // Close on Escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && modalOverlay.classList.contains('active')) {
            closeModal();
        }
    });
});
