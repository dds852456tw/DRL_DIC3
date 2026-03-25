function showTab(tabId) {
    // Hide all tab contents
    const contents = document.querySelectorAll('.tab-content');
    contents.forEach(content => {
        content.classList.remove('active');
    });

    // Remove active class from buttons
    const buttons = document.querySelectorAll('.tab-btn');
    buttons.forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab content
    const selectedContent = document.getElementById(tabId);
    if(selectedContent) {
        selectedContent.classList.add('active');
    }

    // Add active class to clicked button
    const activeBtn = Array.from(buttons).find(btn => btn.getAttribute('onclick').includes(tabId));
    if(activeBtn) {
        activeBtn.classList.add('active');
    }
}

// Add subtle floating interactions to images
document.addEventListener('DOMContentLoaded', () => {
    const images = document.querySelectorAll('.plot-img');
    images.forEach(img => {
        img.addEventListener('mousemove', (e) => {
            const rect = img.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const xOffset = ((x / rect.width) - 0.5) * 5;
            const yOffset = ((y / rect.height) - 0.5) * 5;
            
            img.style.transform = `perspective(1000px) rotateY(${xOffset}deg) rotateX(${-yOffset}deg) scale3d(1.02, 1.02, 1.02)`;
        });
        
        img.addEventListener('mouseleave', () => {
            img.style.transform = 'perspective(1000px) rotateY(0deg) rotateX(0deg) scale3d(1, 1, 1)';
            img.style.transition = 'transform 0.5s ease';
        });
        
        img.addEventListener('mouseenter', () => {
            img.style.transition = 'transform 0.1s ease';
        });
    });
});
