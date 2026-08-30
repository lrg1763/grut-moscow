/**
 * Audit EN dish descriptions for menu items.
 * Run: node scripts/audit-dish-translations.mjs
 *
 * When adding a dish to menu.json, add both description.ru and description.en
 * in src/i18n/dishTranslations.js.
 */
import { readFileSync } from 'node:fs'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { dirname, join } from 'node:path'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const menu = JSON.parse(readFileSync(join(root, 'public/menu.json'), 'utf8'))

const { dishTranslations, getDishDescription } = await import(
  pathToFileURL(join(root, 'src/i18n/dishTranslations.js')).href
)

const CYRILLIC = /[А-Яа-яЁё]/

function getEnSource(dish) {
  const section = dishTranslations[dish.sectionId]
  const tr = section?.[dish.name]
  const fromMenu = typeof dish.description === 'string' ? dish.description.trim() : ''
  const en = tr?.description?.en?.trim()
  if (en) return { source: 'explicit', text: en }
  if (fromMenu) return { source: 'menu.json', text: fromMenu }
  const ru = tr?.description?.ru?.trim()
  const auto = getDishDescription(dish, 'en')
  if (ru && auto) return { source: 'auto', text: auto }
  return { source: 'missing', text: '' }
}

const rows = menu.dishes.map((dish) => {
  const section = dishTranslations[dish.sectionId]
  const hasEntry = Boolean(section?.[dish.name])
  const { source, text } = getEnSource(dish)
  const cyrillic = CYRILLIC.test(text)
  return { sectionId: dish.sectionId, name: dish.name, hasEntry, source, cyrillic, text }
})

const counts = { explicit: 0, 'menu.json': 0, auto: 0, missing: 0, cyrillic: 0, noEntry: 0 }

for (const row of rows) {
  counts[row.source] = (counts[row.source] ?? 0) + 1
  if (row.cyrillic) counts.cyrillic += 1
  if (!row.hasEntry) counts.noEntry += 1
}

console.log('Dish EN description audit')
console.log('=========================')
console.log(`Total menu dishes: ${rows.length}`)
console.log(`explicit:   ${counts.explicit}`)
console.log(`menu.json:  ${counts['menu.json']}`)
console.log(`auto:       ${counts.auto}`)
console.log(`missing:    ${counts.missing}`)
console.log(`Cyrillic in EN output: ${counts.cyrillic}`)
console.log(`Missing dishTranslations entry: ${counts.noEntry}`)
console.log('')

const problems = rows.filter((r) => r.source !== 'explicit' || r.cyrillic || !r.hasEntry)
if (problems.length === 0) {
  console.log('OK — all dishes use explicit EN descriptions without Cyrillic.')
  process.exit(0)
}

console.log('Issues:')
for (const row of problems) {
  const flags = [
    !row.hasEntry ? 'NO_ENTRY' : null,
    row.source !== 'explicit' ? row.source.toUpperCase() : null,
    row.cyrillic ? 'CYRILLIC' : null,
  ].filter(Boolean).join(', ')
  console.log(`- [${row.sectionId}] ${row.name} (${flags})`)
}

process.exit(1)
