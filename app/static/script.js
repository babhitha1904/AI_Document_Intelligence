
// Common helper for API requests
async function callAPI(url, options = {}, timeout = 240000) {
    const controller = new AbortController();

    const timeoutId = setTimeout(() => {
        controller.abort();
    }, timeout);

    try {
        const response = await fetch(url, {
            ...options,
            signal: controller.signal
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Something went wrong."
            );
        }

        return data;

    } catch (error) {
        if (error.name === "AbortError") {
            throw new Error(
                "The AI is taking too long. Try a smaller PDF or question."
            );
        }

        throw error;

    } finally {
        clearTimeout(timeoutId);
    }
}


// PDF Upload
const uploadForm = document.getElementById("uploadForm");

if (uploadForm) {

    uploadForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const pdfFile = document.getElementById("pdfFile");
        const uploadStatus = document.getElementById("uploadStatus");

        if (!pdfFile.files.length) {
            uploadStatus.textContent = "Please select a PDF file.";
            return;
        }

        const formData = new FormData();

        formData.append("pdf", pdfFile.files[0]);

        uploadStatus.textContent =
            "Uploading and processing your PDF...";

        try {
            const data = await callAPI(
                "/upload",
                {
                    method: "POST",
                    body: formData
                },
                120000
            );

            uploadStatus.textContent =
                `✓ ${data.message} ${data.pages} pages and ${data.chunks} chunks processed.`;

        } catch (error) {
            uploadStatus.textContent = error.message;
        }
    });
}


// AI Chat
const askButton = document.getElementById("askButton");

if (askButton) {

    const questionInput = document.getElementById("question");
    const result = document.getElementById("result");

    async function askDocumentQuestion() {

        const question = questionInput.value.trim();

        if (!question) {
            result.textContent = "Please enter a question.";
            return;
        }

        askButton.disabled = true;
        askButton.textContent = "Thinking...";

        result.textContent =
            "Reading your PDF and generating an AI answer...";

        try {

            const data = await callAPI(
                "/ask",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        question: question
                    })
                },
                240000
            );

            let output = data.answer || "No answer generated.";

            if (data.sources && data.sources.length > 0) {

                output += "\n\nSOURCE REFERENCES\n";

                data.sources.forEach(source => {
                    output +=
                        `Page ${source.page} | Relevance: ${source.relevance}\n`;
                });
            }

            result.textContent = output;

        } catch (error) {

            result.textContent = error.message;

        } finally {

            askButton.disabled = false;
            askButton.textContent = "Ask AI →";
        }
    }

    askButton.addEventListener(
        "click",
        askDocumentQuestion
    );

    questionInput.addEventListener("keydown", function(event) {

        if (event.key === "Enter") {
            askDocumentQuestion();
        }
    });
}


// Document Summary
const summaryButton = document.getElementById("summaryButton");

if (summaryButton) {

    const result = document.getElementById("result");

    summaryButton.addEventListener("click", async function() {

        summaryButton.disabled = true;
        summaryButton.textContent = "Generating...";

        result.textContent =
            "Analyzing your PDF and preparing the summary. Please wait...";

        try {

            const data = await callAPI(
                "/summary",
                {
                    method: "GET"
                },
                240000
            );

            result.textContent = data.summary;

        } catch (error) {

            result.textContent = error.message;

        } finally {

            summaryButton.disabled = false;
            summaryButton.textContent = "Generate Summary →";
        }
    });
}


