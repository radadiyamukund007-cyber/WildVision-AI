import "./LoadingScreen.css";

function LoadingScreen() {
  return (
    <div className="loading-container">
      <div className="loading-card">
        <div className="loader"></div>

        <h2>Analyzing Image...</h2>

        <p>🧠 Loading TensorFlow Model</p>

        <p>🔍 Identifying Animal</p>

        <p>📖 Fetching Wikipedia Information</p>

        <p>✅ Almost Done...</p>

        <div className="loading-bar">
          <div className="loading-progress"></div>
        </div>
      </div>
    </div>
  );
}

export default LoadingScreen;
