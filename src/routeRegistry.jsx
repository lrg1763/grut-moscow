import { lazy } from 'react'

const AboutPage = lazy(() => import('./pages/AboutPage'))
const MenuPage = lazy(() => import('./pages/MenuPage'))
const BanquetsPage = lazy(() => import('./pages/BanquetsPage'))
const GalleryPage = lazy(() => import('./pages/GalleryPage'))
const EventsPage = lazy(() => import('./pages/EventsPage'))
const LoyaltyPage = lazy(() => import('./pages/LoyaltyPage'))
const CocktailsPage = lazy(() => import('./pages/CocktailsPage'))
const BookingPage = lazy(() => import('./pages/BookingPage'))
const ContactsPage = lazy(() => import('./pages/ContactsPage'))
const PrivacyPolicyPage = lazy(() => import('./pages/PrivacyPolicyPage'))
const PersonalDataPolicyPage = lazy(() => import('./pages/PersonalDataPolicyPage'))
const DownloadMenuPage = lazy(() => import('./pages/DownloadMenuPage'))

/** Path, i18n nav key, page component, document meta — single source for router + header nav + meta. */
export const ROUTE_ENTRIES = [
  {
    path: '/about',
    navKey: 'navAbout',
    Component: AboutPage,
    meta: { titleKey: 'pageTitleAbout', descriptionKey: 'pageDescriptionAbout' },
  },
  {
    path: '/menu',
    navKey: 'navMenu',
    Component: MenuPage,
    meta: { titleKey: 'pageTitleMenu', descriptionKey: 'pageDescriptionMenu' },
  },
  {
    path: '/banquets',
    navKey: 'navBankety',
    Component: BanquetsPage,
    meta: { titleKey: 'pageTitleBanquets', descriptionKey: 'pageDescriptionBanquets' },
  },
  {
    path: '/gallery',
    navKey: 'navGallery',
    Component: GalleryPage,
    meta: { titleKey: 'pageTitleGallery', descriptionKey: 'pageDescriptionGallery' },
  },
  {
    path: '/events',
    navKey: 'navEvents',
    Component: EventsPage,
    meta: { titleKey: 'pageTitleEvents', descriptionKey: 'pageDescriptionEvents' },
  },
  {
    path: '/loyalty',
    navKey: 'navLoyalty',
    Component: LoyaltyPage,
    meta: { titleKey: 'pageTitleLoyalty', descriptionKey: 'pageDescriptionLoyalty' },
  },
  {
    path: '/cocktails',
    navKey: 'navCocktails',
    Component: CocktailsPage,
    meta: { titleKey: 'pageTitleCocktails', descriptionKey: 'pageDescriptionCocktails' },
  },
  {
    path: '/booking',
    navKey: 'navBooking',
    Component: BookingPage,
    meta: { titleKey: 'pageTitleBooking', descriptionKey: 'pageDescriptionBooking' },
  },
  {
    path: '/contacts',
    navKey: 'navContacts',
    Component: ContactsPage,
    meta: { titleKey: 'pageTitleContacts', descriptionKey: 'pageDescriptionContacts' },
  },
]

/** Utility pages: not in main nav. */
export const UTILITY_ROUTE_ENTRIES = [
  {
    path: '/menu/download',
    Component: DownloadMenuPage,
    meta: { titleKey: 'pageTitleDownloadMenu', descriptionKey: 'pageDescriptionDownloadMenu' },
  },
]

/** Legal pages: not in main nav; footer links + router + meta from here. */
export const LEGAL_ROUTE_ENTRIES = [
  {
    path: '/privacy',
    Component: PrivacyPolicyPage,
    meta: { titleKey: 'pageTitlePrivacy', descriptionKey: 'pageDescriptionPrivacy' },
    footerLabelKey: 'footerPrivacy',
  },
  {
    path: '/personal-data',
    Component: PersonalDataPolicyPage,
    meta: { titleKey: 'pageTitlePersonalData', descriptionKey: 'pageDescriptionPersonalData' },
    footerLabelKey: 'footerPersonalData',
  },
]

export const APP_LAYOUT_ROUTES = [...ROUTE_ENTRIES, ...UTILITY_ROUTE_ENTRIES, ...LEGAL_ROUTE_ENTRIES]

export const NAV_ROUTES = ROUTE_ENTRIES.map(({ path, navKey }) => ({ path, navKey }))
