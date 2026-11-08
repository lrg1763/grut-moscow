const DECIMAL_COMMA_PLACEHOLDER = '\uE000'

/** Дозировки вида «50 мл», «10 г», «0,5 шт» — в составе оставляем только общий объём. */
const QUANTITY_PATTERN = /\s*\d+(?:[.,]\d+)?\s*(?:мл|ml|гр|г|g|шт|pc|pcs)(?![а-яёa-z0-9])\.?/gi

function stripQuantities(text) {
  return text
    .replace(QUANTITY_PATTERN, '')
    .replace(/\s{2,}/g, ' ')
    .replace(/\s+([,.;:])/g, '$1')
    .trim()
}

export function parseComposition(composition) {
  if (!composition) return { ingredients: [], garnish: '', totalMl: 0 }
  const garnishMatch = composition.match(/(?:Украшение|Garnish):\s*([^.]+)/i)
  const beforeGarnish = garnishMatch ? composition.split(/(?:Украшение|Garnish):/i)[0] : composition
  const garnish = garnishMatch ? stripQuantities(garnishMatch[1].trim().replace(/\.$/, '')) : ''
  const beforeSplit = beforeGarnish.replace(/(\d),(\d)/g, `$1${DECIMAL_COMMA_PLACEHOLDER}$2`)
  const ingredientParts = beforeSplit
    .split(/,\s*|\.\s+/)
    .map((s) => s.trim().replace(/\.$/, '').replaceAll(DECIMAL_COMMA_PLACEHOLDER, ','))
    .filter(Boolean)
  const ingredients = ingredientParts.map((s) => {
    const cleaned = stripQuantities(s.replace(/^\s*[•\-]\s*/, '').trim())
    return cleaned ? cleaned.charAt(0).toUpperCase() + cleaned.slice(1) : ''
  }).filter(Boolean)
  const mlMatches = composition.matchAll(/(\d+)\s*(?:мл|ml)/gi)
  const totalMl = [...mlMatches].reduce((sum, m) => sum + parseInt(m[1], 10), 0)
  return { ingredients, garnish, totalMl }
}

export function formatCocktailVolume(totalMl, lang) {
  if (!totalMl) return null
  return lang === 'en' ? `${totalMl} ml` : `${totalMl} мл`
}
