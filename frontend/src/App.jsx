import { useState } from "react";
import LoadingScreen from "./components/LoadingScreen";
import Navbar from "./components/Navbar";
import Hero from "./components/Hero";
import ResultCard from "./components/ResultCard";

import { predictAnimal } from "./services/api";

function App() {
  const [loading, setLoading] = useState(false);

  const [result, setResult] = useState(null);

  const handleImageUpload = async (file) => {
    setLoading(true);

    try {
      const data = await predictAnimal(file);

      setResult(data);
    } catch (error) {
      console.error(error);

      alert("Prediction Failed");
    }

    setLoading(false);
  };

  return (
    <>
      <Navbar />

      <Hero onImageUpload={handleImageUpload} />

      {loading && <LoadingScreen />}

      <ResultCard result={result} />
    </>
  );
}

export default App;
