import {useState} from "react";
import API from "../services/api";
import "./AnimalInfo.css";

function AnimalPredictor(){

    const [image,setImage]=useState(null);
    const [preview,setPreview]=useState(null);
    const [result,setResult]=useState(null);


    const handleImage=(e)=>{

        const file=e.target.files[0];

        setImage(file);

        setPreview(
            URL.createObjectURL(file)
        );
    }


    const predictAnimal=async()=>{

        const formData=new FormData();

        formData.append(
            "file",
            image
        );


        const response=await API.post(
            "/predict",
            formData,
            {
                headers:{
                    "Content-Type":"multipart/form-data"
                }
            }
        );


        setResult(response.data);

    }



    return (

        <div>

            <h1>
                🐾 WildVision AI
            </h1>


            <input 
            type="file"
            accept="image/*"
            onChange={handleImage}
            />


            {
                preview &&
                <img 
                src={preview}
                width="300"
                />
            }



            <br/>

            <button onClick={predictAnimal}>
                Predict Animal
            </button>



            {
                result &&
                <div>

                    <h2>
                    Animal:
                    {result.animal}
                    </h2>


                    <h3>
                    Confidence:
                    {result.confidence}%
                    </h3>


                    <p>
                    {result.information.summary}
                    </p>

                </div>
            }


        </div>

    )

}


export default AnimalPredictor;
