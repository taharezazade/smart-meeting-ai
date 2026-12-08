import { Link } from "react-router-dom";

import { Add, AudioSquare, Clock, DocumentText, Activity } from "iconsax-react";

const stats = [
  {
    title: "تعداد جلسات",
    value: "۰",
    icon: DocumentText,
  },
  {
    title: "جلسات در حال پردازش",
    value: "۰",
    icon: Activity,
  },
  {
    title: "جلسات تحلیل‌شده",
    value: "۰",
    icon: AudioSquare,
  },
  {
    title: "تاریخچه",
    value: "۰",
    icon: Clock,
  },
];

export default function Dashboard() {
  return (
    <section className="mx-auto w-full max-w-7xl space-y-6 sm:space-y-8">
      <div className="glass-panel relative overflow-hidden p-5 sm:p-8 lg:p-12">
        <div className="relative z-10 max-w-2xl">
          <span className="text-xs font-bold text-primary sm:text-sm">
            هوش مصنوعی در خدمت جلسات شما
          </span>

          <h1 className="mt-4 text-2xl font-black leading-relaxed sm:text-3xl lg:text-4xl">
            به Smart Meeting AI خوش آمدید
          </h1>

          <p className="mt-4 text-sm leading-8 text-base-content/60 sm:text-base">
            فایل صوتی یا تصویری جلسات، کلاس‌ها و سمینارها را تحلیل کنید. متن
            پیاده‌سازی‌شده، خلاصه مدیریتی، تصمیمات و وظایف قابل پیگیری را دریافت
            کنید.
          </p>

          <Link
            to="/analyze"
            className="btn btn-primary mt-6 w-full rounded-xl sm:mt-7 sm:w-auto sm:px-6"
          >
            <Add size={20} />
            شروع تحلیل جدید
          </Link>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-3 min-[480px]:grid-cols-2 xl:grid-cols-4 sm:gap-4">
        {stats.map(({ title, value, icon: Icon }) => (
          <div
            key={title}
            className="glass-panel flex min-w-0 items-center gap-3 p-4 sm:gap-4 sm:p-5"
          >
            <div className="grid size-11 shrink-0 place-items-center rounded-2xl bg-primary/10 text-primary sm:size-12">
              <Icon size={24} />
            </div>

            <div className="min-w-0">
              <p className="truncate text-xs text-base-content/55 sm:text-sm">
                {title}
              </p>

              <p className="mt-1 text-xl font-black sm:text-2xl">{value}</p>
            </div>
          </div>
        ))}
      </div>

      <div className="glass-panel p-5 sm:p-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h2 className="font-black">جلسات اخیر</h2>

          <Link
            to="/history"
            className="text-xs font-bold text-primary sm:text-sm"
          >
            مشاهده تاریخچه
          </Link>
        </div>

        <div className="py-10 text-center text-sm text-base-content/50 sm:py-12">
          هنوز جلسه‌ای برای نمایش وجود ندارد.
        </div>
      </div>
    </section>
  );
}
