import { useLangContext } from '../context/LangContext'
import { getDishName, formatDishWeight } from '../i18n'
import PriceWithRuble from './PriceWithRuble'
import DishPhoto from './DishPhoto'

export default function DishGrid({ dishes, onSelectDish }) {
  const { lang } = useLangContext()

  return (
    <div className="dish-grid">
      {dishes.map((dish) => {
        const name = getDishName(dish, lang)
        const weightLine = formatDishWeight(dish, lang)
        return (
          <button
            key={`${dish.sectionId}-${dish.name}`}
            type="button"
            className="dish-card"
            onClick={() => onSelectDish(dish)}
          >
            <DishPhoto
              dish={dish}
              name={name}
              imageWrapClassName="dish-card__image-wrap"
            />
            <span className="dish-card__name">{name}</span>
            {(weightLine || dish.price) && (
              <span className="dish-card__meta-row">
                {weightLine && <span className="dish-card__weight-part">{weightLine}</span>}
                {weightLine && dish.price && (
                  <span className="dish-card__meta-sep" aria-hidden="true">·</span>
                )}
                {dish.price && (
                  <PriceWithRuble className="dish-card__price" value={dish.price} />
                )}
              </span>
            )}
          </button>
        )
      })}
    </div>
  )
}
