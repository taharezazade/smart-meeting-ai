import { useLocation } from "react-router-dom";

import { Notification, SearchNormal1 } from "iconsax-react";

const pageTitles = {
  "/": "داشبورد",
  "/analyze": "تحلیل جدید",
  "/history": "تاریخچه جلسات",
  "/settings": "تنظیمات",
};

export default function Navbar({ onMenuClick }) {
  const { pathname } = useLocation();

  const title = pathname.startsWith("/meetings/")
    ? "جزئیات جلسه"
    : pageTitles[pathname] || "Smart Meeting AI";

  return (
    <header className="sticky top-0 z-30 flex h-16 w-full shrink-0 items-center justify-between gap-3 border-b border-base-300 bg-base-100/85 px-4 backdrop-blur-xl sm:h-20 sm:px-6 lg:px-10">
      <div className="flex min-w-0 items-center gap-3">
        <button
          type="button"
          onClick={onMenuClick}
          aria-label="باز کردن منو"
          className="btn btn-ghost btn-square btn-sm shrink-0 lg:hidden"
        >
          <span className="flex w-5 flex-col gap-1">
            <span className="h-0.5 w-full rounded-full bg-current" />
            <span className="h-0.5 w-full rounded-full bg-current" />
            <span className="h-0.5 w-full rounded-full bg-current" />
          </span>
        </button>

        <div className="min-w-0">
          <h2 className="truncate text-base font-black sm:text-lg">{title}</h2>

          <p className="mt-1 hidden truncate text-xs text-base-content/50 sm:block">
            سامانه هوشمند مدیریت و تحلیل جلسات
          </p>
        </div>
      </div>

      <div className="flex shrink-0 items-center gap-1 sm:gap-3">
        <button
          type="button"
          aria-label="جستجو"
          className="btn btn-ghost btn-circle btn-sm sm:btn-md"
        >
          <SearchNormal1 size={20} />
        </button>

        <button
          type="button"
          aria-label="اعلان‌ها"
          className="btn btn-ghost btn-circle btn-sm sm:btn-md"
        >
          <Notification size={20} />
        </button>

        <div className="grid size-9 place-items-center rounded-xl bg-primary/10 text-sm font-black text-primary sm:size-10">
          T
        </div>
      </div>
    </header>
  );
}
