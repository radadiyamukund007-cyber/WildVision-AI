import UploadCard from "./UploadCard";
import "./Hero.css";

function Hero({ onImageUpload }) {
  return (
    <div className="hero">
      <div className="overlay">
        <UploadCard onImageUpload={onImageUpload} />
      </div>
    </div>
  );
}

export default Hero;
