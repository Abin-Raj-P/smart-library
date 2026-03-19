// QR Scanner utility
function initQRScanner(elementId, onScan) {
    if (typeof Html5Qrcode === 'undefined') {
        console.warn('QR scanner library not loaded');
        return;
    }
    const scanner = new Html5Qrcode(elementId);
    scanner.start(
        { facingMode: "environment" },
        { fps: 10, qrbox: { width: 250, height: 250 } },
        (decodedText) => {
            onScan(decodedText);
            scanner.stop();
        },
        (error) => { }
    ).catch(err => {
        console.error('QR Scanner error:', err);
    });
    return scanner;
}

// Auto-init if #reader element exists
document.addEventListener('DOMContentLoaded', function () {
    const reader = document.getElementById('reader');
    if (reader) {
        initQRScanner('reader', function (text) {
            alert('Scanned: ' + text);
        });
    }
});