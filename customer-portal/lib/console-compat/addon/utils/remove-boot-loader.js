export default function removeBootLoader() {
    if (typeof document === 'undefined') {
        return;
    }

    const bootLoaderElement = document.getElementById('boot-loader');
    if (bootLoaderElement && typeof bootLoaderElement.remove === 'function') {
        bootLoaderElement.remove();
    }
}
