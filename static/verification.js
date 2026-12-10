const statusScript = document.currentScript;
const statusCells = document.querySelectorAll("[data-requirement-id]");

if (statusCells.length) {
    async function refreshVerification() {
        try {
            const response = await fetch(statusScript.dataset.endpoint, { cache: "no-store" });
            if (!response.ok) return;

            const statuses = await response.json();
            for (const cell of statusCells) {
                const status = statuses[cell.dataset.requirementId];
                if (status && status !== cell.textContent) {
                    cell.textContent = status;
                }
            }
        } catch {
            // Retry after a temporary connection failure.
        } finally {
            window.setTimeout(refreshVerification, 3000);
        }
    }

    window.setTimeout(refreshVerification, 3000);
}
