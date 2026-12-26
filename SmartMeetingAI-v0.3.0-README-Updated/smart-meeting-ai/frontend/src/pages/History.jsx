import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { Clock, DocumentText, Music } from "iconsax-react";

import toast from "react-hot-toast";

import { meetingApi } from "../services/api";

export default function History() {
  const [meetings, setMeetings] = useState([]);

  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchMeetings() {
      try {
        const response = await meetingApi.getAll();

        setMeetings(response.data);
      } catch {
        toast.error("دریافت تاریخچه جلسات ناموفق بود.");
      } finally {
        setLoading(false);
      }
    }

    fetchMeetings();
  }, []);

  return (
    <section className="mx-auto max-w-5xl space-y-7">
      <div>
        <p className="mb-2 text-sm font-semibold text-primary">آرشیو جلسات</p>

        <h1 className="text-3xl font-black">تاریخچه تحلیل‌ها</h1>
      </div>

      {loading ? (
        <div className="grid min-h-64 place-items-center">
          <span className="loading loading-spinner loading-lg text-primary" />
        </div>
      ) : meetings.length === 0 ? (
        <div className="glass-panel p-12 text-center">
          <DocumentText size={48} className="mx-auto mb-5 text-primary" />

          <h2 className="mb-3 text-xl font-bold">هنوز جلسه‌ای ثبت نشده است.</h2>

          <p className="mb-6 text-sm text-base-content/60">
            اولین فایل صوتی یا ویدئویی خود را بارگذاری کنید.
          </p>

          <Link to="/analyze" className="btn btn-primary rounded-xl">
            شروع تحلیل جدید
          </Link>
        </div>
      ) : (
        <div className="space-y-4">
          {meetings.map((meeting) => (
            <Link
              key={meeting.id}
              to={`/meetings/${meeting.id}`}
              className="glass-panel flex items-center gap-4 p-5 transition hover:-translate-y-1"
            >
              <div className="grid size-12 shrink-0 place-items-center rounded-xl bg-primary/10 text-primary">
                <Music size={25} />
              </div>

              <div className="min-w-0 flex-1">
                <h3 className="truncate font-bold">{meeting.title}</h3>

                <p className="mt-1 truncate text-xs text-base-content/55">
                  {meeting.original_filename}
                </p>
              </div>

              <div className="hidden items-center gap-2 text-xs text-base-content/55 sm:flex">
                <Clock size={16} />

                {new Date(meeting.created_at).toLocaleDateString("fa-IR")}
              </div>

              <span className={`badge badge-outline ${meeting.status === "failed" ? "badge-error" : meeting.status === "completed" ? "badge-success" : "badge-warning"}`}>
                {{ uploaded: "دریافت‌شده", queued: "در صف", processing: "در حال پردازش", completed: "تکمیل‌شده", failed: "ناموفق" }[meeting.status] || meeting.status}
              </span>
            </Link>
          ))}
        </div>
      )}
    </section>
  );
}
