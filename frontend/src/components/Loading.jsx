import "./Loading.css";

function Loading() {

    return (

        <div className="loading-overlay">

            <div className="loader"></div>

            <h2>Analyzing Image...</h2>

            <p>TensorFlow AI is identifying the animal</p>

        </div>

    );

}

export default Loading;