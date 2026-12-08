import { NavLink } from "react-router-dom";

import {
  Home2,
  AddSquare,
  Clock,
  Setting2,
  AudioSquare,
  CloseCircle,
} from "iconsax-react";

const APP_VERSION = "0.2.0";

const navigation = [
  {
    title: "داشبورد",
    path: "/",
    icon: Home2,
  },
  {
    title: "تحلیل جدید",
    path: "/analyze",
    icon: AddSquare,
  },
  {
    title: "تاریخچه جلسات",
    path: "/history",
    icon: Clock,
  },
  {
    title: "تنظیمات",
    path: "/settings",
    icon: Setting2,
  },
];

export default function Sidebar({ isOpen, onClose }) {
  return (
    <aside
      className={`fixed inset-y-0 right-0 z-50 flex w-72 max-w-[85vw] shrink-0 flex-col border-l border-base-300 bg-base-100 p-5 shadow-2xl transition-transform duration-300 lg:static lg:z-auto lg:w-64 lg:max-w-none lg:translate-x-0 lg:shadow-none ${
        isOpen ? "translate-x-0" : "translate-x-full"
      }`}
    >
      <div className="mb-10 flex items-center justify-between gap-3 px-2">
        <div className="flex min-w-0 items-center gap-3">
          <div className="grid size-11 shrink-0 place-items-center rounded-2xl bg-primary text-primary-content">
            <AudioSquare size={25} variant="Bulk" />
          </div>

          <div className="min-w-0">
            <h1 className="truncate font-black">Smart Meeting AI</h1>
            <p className="text-xs text-base-content/50">هوش صوتی جلسات</p>
          </div>
        </div>

        <button
          type="button"
          className="btn btn-ghost btn-circle btn-sm lg:hidden"
          onClick={onClose}
          aria-label="بستن منو"
        >
          <CloseCircle size={22} />
        </button>
      </div>

      <p className="mb-3 px-3 text-xs font-bold text-base-content/40">
        منوی اصلی
      </p>

      <nav className="flex flex-col gap-2">
        {navigation.map(({ title, path, icon: Icon }) => (
          <NavLink
            key={path}
            to={path}
            end={path === "/"}
            onClick={onClose}
            className={({ isActive }) =>
              `flex min-h-12 items-center gap-3 rounded-xl px-4 py-3 text-sm font-semibold transition-all duration-200 ${
                isActive
                  ? "bg-primary text-primary-content shadow-lg shadow-primary/15"
                  : "text-base-content/65 hover:bg-base-200 hover:text-base-content"
              }`
            }
          >
            <Icon size={21} variant="Linear" />
            <span>{title}</span>
          </NavLink>
        ))}
      </nav>

      <div className="mt-auto rounded-2xl bg-base-200 p-4">
        <p className="text-sm font-bold">Smart Meeting AI</p>
        <p className="mt-1 text-xs text-base-content/50">نسخه {APP_VERSION}</p>
      </div>
    </aside>
  );
}
