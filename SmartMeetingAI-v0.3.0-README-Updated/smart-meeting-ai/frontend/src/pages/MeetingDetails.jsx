import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import toast from "react-hot-toast";
import { ArrowRight, DocumentText, Music, Clock, Refresh, DocumentDownload } from "iconsax-react";
import { meetingApi } from "../services/api";

const statusLabels = {
  uploaded: "دریافت‌شده",
  queued: "در صف پردازش",
  processing: "در حال پردازش",
  completed: "تکمیل‌شده",
  failed: "ناموفق",
};

export default function MeetingDetails() {
  const { meetingId } = useParams();
  const [meeting, setMeeting] = useState(null);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);
  const [editing, setEditing] = useState(false);
  const [transcriptText, setTranscriptText] = useState("");
  const editingRef = useRef(false);

  const fetchMeeting = useCallback(async () => {
    try {
      const { data } = await meetingApi.getById(meetingId);
      setMeeting(data);
      if (!editingRef.current) setTranscriptText(data.transcript?.text || "");
    } catch {
      toast.error("اطلاعات جلسه دریافت نشد.");
    } finally {
      setLoading(false);
    }
  }, [meetingId]);

  useEffect(() => { fetchMeeting(); }, [fetchMeeting]);

  useEffect(() => {
    if (!meeting || !["queued", "processing"].includes(meeting.status)) return undefined;
    const timer = window.setInterval(fetchMeeting, 2500);
    return () => window.clearInterval(timer);
  }, [meeting?.status, fetchMeeting, meeting]);

  async function runIntelligence() {
    try {
      setAnalyzing(true);
      const { data } = await meetingApi.analyzeIntelligence(meetingId);
      setMeeting(data);
      toast.success("تحلیل جلسه آماده شد.");
    } catch (error) {
      toast.error(error.response?.data?.detail || "تحلیل جلسه ناموفق بود.");
    } finally { setAnalyzing(false); }
  }

  async function saveTranscript() {
    try {
      const { data } = await meetingApi.updateTranscript(meetingId, transcriptText);
      setMeeting(data);
      setEditing(false);
      editingRef.current = false;
      toast.success("متن ذخیره شد.");
    } catch (error) { toast.error(error.response?.data?.detail || "ذخیره متن ناموفق بود."); }
  }

  if (loading) return <div className="grid min-h-64 place-items-center"><span className="loading loading-spinner loading-lg text-primary" /></div>;
  if (!meeting) return <section className="glass-panel mx-auto max-w-3xl p-8 text-center"><h2 className="text-xl font-bold">جلسه پیدا نشد.</h2><Link to="/history" className="btn btn-primary mt-5">مشاهده تاریخچه</Link></section>;

  return (
    <section className="mx-auto max-w-5xl space-y-6" dir="rtl">
      <Link to="/history" className="btn btn-accent btn-sm rounded-lg"><ArrowRight size={18} />بازگشت به تاریخچه</Link>
      <div className="glass-panel space-y-6 p-6 md:p-8">
        <header><p className="mb-2 text-sm font-semibold text-primary">جزئیات جلسه</p><h1 className="text-2xl font-black">{meeting.title}</h1></header>
        <div className="grid gap-4 md:grid-cols-3">
          <div className="glass-chip flex items-center gap-3 p-4"><Music className="text-primary" size={24} /><div className="min-w-0"><p className="text-xs text-base-content/50">نام فایل</p><p className="truncate text-sm font-semibold">{meeting.original_filename}</p></div></div>
          <div className="glass-chip flex items-center gap-3 p-4"><DocumentText className="text-primary" size={24} /><div><p className="text-xs text-base-content/50">زبان</p><p className="text-sm font-semibold">{meeting.language}</p></div></div>
          <div className="glass-chip flex items-center gap-3 p-4"><Clock className="text-primary" size={24} /><div><p className="text-xs text-base-content/50">وضعیت</p><p className="text-sm font-semibold">{statusLabels[meeting.status] || meeting.status}</p></div></div>
        </div>
        { ["queued", "processing"].includes(meeting.status) && <div className="space-y-2"><progress className="progress progress-primary w-full" value={meeting.progress} max="100" /><p className="text-sm text-base-content/60">پردازش فایل: {meeting.progress}%</p></div> }
        {meeting.status === "failed" && <div className="space-y-3"><div className="alert alert-error">{meeting.error || "پردازش با خطا مواجه شد."}</div><button className="btn btn-outline btn-sm" onClick={async () => { try { await meetingApi.reprocess(meetingId); await fetchMeeting(); toast.success("پردازش مجدد آغاز شد."); } catch (error) { toast.error(error.response?.data?.detail || "پردازش مجدد ناموفق بود."); } }}>تلاش مجدد</button></div>}
        {meeting.transcript?.text && <section className="space-y-3"><div className="flex flex-wrap items-center justify-between gap-2"><h2 className="text-lg font-bold">متن پیاده‌سازی‌شده</h2><div className="flex gap-2">{editing ? <><button className="btn btn-primary btn-sm" onClick={saveTranscript}>ذخیره</button><button className="btn btn-ghost btn-sm" onClick={() => { setEditing(false); editingRef.current = false; setTranscriptText(meeting.transcript.text); }}>انصراف</button></> : <button className="btn btn-outline btn-sm" onClick={() => { setEditing(true); editingRef.current = true; }}>ویرایش متن</button>}</div></div>{editing ? <textarea className="textarea textarea-bordered min-h-52 w-full leading-8" value={transcriptText} onChange={(event) => setTranscriptText(event.target.value)} /> : <p className="whitespace-pre-wrap rounded-xl bg-base-200/50 p-5 leading-9">{meeting.transcript.text}</p>}</section>}
        {meeting.status === "completed" && <div className="flex flex-wrap gap-2"><button className="btn btn-primary btn-sm" disabled={analyzing} onClick={runIntelligence}>{analyzing ? <span className="loading loading-spinner" /> : <Refresh size={17} />}تحلیل هوشمند متن</button>{["txt", "json", "srt", "vtt", "docx", "pdf"].map((format) => <a key={format} className="btn btn-outline btn-sm" href={meetingApi.exportUrl(meetingId, format)}><DocumentDownload size={16} />{format.toUpperCase()}</a>)}</div>}
        {meeting.summary && <section className="space-y-3"><h2 className="text-lg font-bold">خلاصه جلسه</h2><p className="rounded-xl bg-base-200/50 p-5 leading-8">{meeting.summary}</p><h3 className="font-bold">موضوعات کلیدی</h3><div className="flex flex-wrap gap-2">{meeting.key_topics?.map((topic) => <span className="badge badge-outline" key={topic}>{topic}</span>)}</div>{meeting.decisions?.length > 0 && <><h3 className="font-bold">تصمیمات استخراج‌شده</h3><ul className="list-inside list-disc space-y-2">{meeting.decisions.map((item, index) => <li key={index}>{item}</li>)}</ul></>}{meeting.action_items?.length > 0 && <><h3 className="font-bold">اقدامات پیشنهادی از متن</h3><ul className="list-inside list-disc space-y-2">{meeting.action_items.map((item, index) => <li key={index}>{item.description}</li>)}</ul></>}</section>}
      </div>
    </section>
  );
}
