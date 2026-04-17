/* ---------- IMAGE PREVIEW ---------- */

const cropImageInput =
document.getElementById("cropImage");

const preview =
document.getElementById("previewImage");

cropImageInput.addEventListener("change", () => {

    const file = cropImageInput.files[0];

    if (!file) return;

    preview.src =
        URL.createObjectURL(file);

    preview.style.display = "block";

});


/* ---------- ANALYZE FUNCTION ---------- */

async function analyzeCrop() {

    const file =
        cropImageInput.files[0];

    const note =
        document.getElementById("cropNote").value;

    if (!file) {

        alert("Upload an image first");

        return;
    }

    const formData =
        new FormData();

    formData.append("image", file);
    formData.append("text", note);

    document.getElementById("cropResult")
        .innerText =
        "Analyzing crop...";

    try {

        const res = await fetch(
            "/analyze-crop",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await res.json();

        document.getElementById("cropResult")
            .innerText =
            data.result;

    }

    catch (error) {

        document.getElementById("cropResult")
            .innerText =
            "Analysis failed.";

    }

}