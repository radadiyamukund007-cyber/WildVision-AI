import "./ResultCard.css";

function ResultCard({ result }) {
  if (!result) return null;

  const confidence = result.confidence;

  return (
    <div className="result-container">
      <div className="result-header">
        <h1>{result.animal}</h1>
        <p>Animal Identified Successfully</p>
      </div>

      <div className="confidence-section">
        <div className="confidence-top">
          <span>Confidence</span>
          <span>{confidence}%</span>
        </div>

        <div className="progress">
          <div
            className="progress-fill"
            style={{ width: `${confidence}%` }}
          ></div>
        </div>
      </div>

      <div className="wiki-card">
        <h2>📖 About {result.information.title}</h2>

        <p>{result.information.summary}</p>
      </div>
    </div>
  );
}

export default ResultCard;
