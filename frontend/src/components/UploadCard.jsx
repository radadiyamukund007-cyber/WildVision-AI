import React, { useState } from "react";
import "./UploadCard.css";

function UploadCard({ onImageUpload }) {
  const [preview, setPreview] = useState(null);

  const handleFile = (file) => {
    if (!file) return;

    setPreview(URL.createObjectURL(file));

    if (onImageUpload) {
      onImageUpload(file);
    }
  };

  const handleFileChange = (e) => {
    handleFile(e.target.files[0]);
  };

  const handleDragOver = (e) => {
    e.preventDefault();
  };

  const handleDrop = (e) => {
    e.preventDefault();
    handleFile(e.dataTransfer.files[0]);
  };

  return (
    <div className="upload-card">
      <div className="upload-icon">🐾</div>

      <h2>WildVision AI</h2>

      <p className="subtitle">AI Powered Animal Recognition using TensorFlow</p>

      <p className="instruction">
        Upload an image and discover the animal instantly.
      </p>

      <label
        htmlFor="file-input"
        className="drop-zone"
        onDragOver={handleDragOver}
        onDrop={handleDrop}
      >
        {preview ? (
          <img src={preview} alt="Preview" className="preview-image" />
        ) : (
          <>
            <span className="drop-text">Drag & Drop Animal Image</span>

            <span className="file-types">PNG, JPG, JPEG, WEBP</span>
          </>
        )}

        <span className="browse-btn">
          {preview ? "Change Image" : "Browse Image"}
        </span>

        <input
          id="file-input"
          type="file"
          accept="image/*"
          onChange={handleFileChange}
          hidden
        />
      </label>
    </div>
  );
}

export default UploadCard;
