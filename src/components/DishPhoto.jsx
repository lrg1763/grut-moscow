import { getAssetUrl, PLACEHOLDER_IMAGE } from '../constants'

export default function DishPhoto({
  dish,
  name,
  imageWrapClassName = '',
  imageClassName = 'dish-card__image',
}) {
  const imageSrc = getAssetUrl(dish?.image)

  return (
    <div className={imageWrapClassName}>
      <img
        src={imageSrc || PLACEHOLDER_IMAGE}
        alt={name}
        className={imageClassName}
        loading="lazy"
        onError={(e) => {
          e.target.onerror = null
          e.target.src = PLACEHOLDER_IMAGE
        }}
      />
    </div>
  )
}
