import "./AnimalInfo.css";

function AnimalInfo({ info }) {

    if (!info) return null;

    return (

        <section className="info-section">

            <div className="wiki-card">

                <h2>📖 Wikipedia Information</h2>

                <h3>{info.title}</h3>

                <p>{info.summary}</p>

                <a
                    href={info.url}
                    target="_blank"
                    rel="noreferrer"
                    className="wiki-button"
                >
                    Read Full Article →
                </a>

            </div>

        </section>

    );

}

export default AnimalInfo;