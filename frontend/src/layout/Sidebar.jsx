import { NavLink } from "react-router-dom";
import { Home2, AddSquare, Clock, Setting2, AudioSquare } from "iconsax-react";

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

export default function Sidebar() {
  return (
    <aside className="flex w-64 shrink-0 flex-col border-l border-base-300 bg-base-100 p-5">
      <div className="mb-10 flex items-center gap-3 px-2">
        <div className="grid size-11 place-items-center rounded-2xl bg-primary text-primary-content">
          <AudioSquare size={25} variant="Bulk" />
        </div>

        <div>
          <h1 className="font-black">Smart Meeting AI</h1>
          <p className="text-xs text-base-content/50">هوش صوتی جلسات</p>
        </div>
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
            className={({ isActive }) =>
              `flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-semibold transition-all ${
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
        <p className="mt-1 text-xs text-base-content/50">نسخه توسعه 0.1.0</p>
      </div>
    </aside>
  );
}
