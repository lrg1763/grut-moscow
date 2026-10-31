import { Suspense } from 'react'
import { Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import HomePage from './pages/HomePage'
import { APP_LAYOUT_ROUTES } from './routeRegistry'

function PageLoader() {
  return (
    <div className="page-loader" role="status" aria-live="polite" aria-label="Загрузка страницы">
      <span className="page-loader__bar page-loader__bar--title" />
      <span className="page-loader__bar page-loader__bar--wide" />
      <span className="page-loader__bar page-loader__bar--wide" />
      <span className="page-loader__bar page-loader__bar--medium" />
    </div>
  )
}

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<HomePage />} />
        {APP_LAYOUT_ROUTES.map(({ path, Component }) => (
          <Route
            key={path}
            path={path.slice(1)}
            element={
              <Suspense fallback={<PageLoader />}>
                <Component />
              </Suspense>
            }
          />
        ))}
      </Route>
    </Routes>
  )
}
