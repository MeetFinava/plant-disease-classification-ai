import { useState } from 'react';
import Icon from '../components/Icons.jsx';
import { crops, diseases } from '../data/diseases.js';
import { useLanguage } from '../i18n.jsx';

// How each crop's class ids start in the dataset.
const PREFIX = { corn: 'Corn_', cherry: 'Cherry_', pepper: 'Pepper,' };

// Crops for which the model also has a "healthy" class.
const HEALTHY_CROPS = new Set([
  'apple',
  'cherry',
  'corn',
  'grape',
  'peach',
  'pepper',
  'potato',
  'strawberry',
  'tomato',
]);

export default function Guide() {
  const { t, language } = useLanguage();
  const [query, setQuery] = useState('');
  const [selected, setSelected] = useState('');
  const needle = query.trim().toLocaleLowerCase(language);
  const contains = (text) => text.toLocaleLowerCase(language).includes(needle);

  const list = Object.entries(crops)
    .filter(([id]) => !selected || id === selected)
    .map(([id, names]) => {
      const prefix = PREFIX[id] ?? `${names.en}___`;
      const all = Object.entries(diseases)
        .filter(([classId]) => classId.startsWith(prefix))
        .map(([classId, text]) => ({ classId, text: text[language] }));
      const cropMatches = contains(names[language]);
      const items = cropMatches ? all : all.filter((d) => contains(d.text[0]));
      return { id, name: names[language], total: all.length, items, cropMatches };
    })
    .filter((crop) => crop.cropMatches || crop.items.length > 0);

  return (
    <div className="wrap page">
      <h1>{t.guideTitle}</h1>
      <p className="lead">{t.guideIntro}</p>

      <label className="search">
        <Icon name="search" />
        <input
          type="search"
          value={query}
          placeholder={t.search}
          aria-label={t.search}
          onChange={(e) => setQuery(e.target.value)}
        />
      </label>
      <div className="chips" role="group" aria-label={t.cropLabel}>
        {[['', t.allCrops], ...Object.entries(crops).map(([id, names]) => [id, names[language]])].map(
          ([id, name]) => (
            <button key={id} type="button" aria-pressed={selected === id} onClick={() => setSelected(id)}>
              {name}
            </button>
          ),
        )}
      </div>

      {list.length === 0 && <p>{t.noResults}</p>}
      <div className="crop-grid">
        {list.map((crop) => (
          <section key={crop.id} className="card">
            <h2>{crop.name}</h2>
            <p className="hint">
              {crop.total === 0 ? t.healthyOnly : HEALTHY_CROPS.has(crop.id) && t.healthyIncluded}
            </p>
            {crop.items.map(({ classId, text: [name, symptoms, action] }) => (
              <details key={classId}>
                <summary>{name}</summary>
                <h3>{t.symptoms}</h3>
                <p>{symptoms}</p>
                <div className="advice">
                  <h3>{t.action}</h3>
                  <p>{action}</p>
                </div>
              </details>
            ))}
          </section>
        ))}
      </div>
    </div>
  );
}
