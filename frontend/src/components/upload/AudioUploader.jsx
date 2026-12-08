import { useRef, useState } from "react";
import toast from "react-hot-toast";
import { DocumentUpload, Music, CloseCircle } from "iconsax-react";

const ACCEPTED = ".mp3,.wav,.m4a,.ogg,.flac,.webm,.mp4";

export default function AudioUploader() {
  const inputRef = useRef(null);
  const [file, setFile] = useState(null);
  const [dragging, setDragging] = useState(false);

  function selectFile(nextFile) {
    if (!nextFile) return;
    const allowed = /\.(mp3|wav|m4a|ogg|flac|webm|mp4)$/i.test(nextFile.name);
    if (!allowed) {
      toast.error("فرمت فایل پشتیبانی نمی‌شود.");
      return;
    }
    setFile(nextFile);
    toast.success("فایل برای تحلیل انتخاب شد.");
  }

  return (
    <div
      className={`glass-panel upload-zone p-8 text-center transition-all duration-300 md:p-12 ${dragging ? "upload-zone-active" : ""}`}
      onDragOver={(event) => { event.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={(event) => {
        event.preventDefault();
        setDragging(false);
        selectFile(event.dataTransfer.files?.[0]);
      }}
    >
      <input
        ref={inputRef}
        type="file"
        accept={ACCEPTED}
        className="hidden"
        onChange={(event) => selectFile(event.target.files?.[0])}
      />
      <div className="upload-orb mx-auto mb-6 grid size-20 place-items-center rounded-3xl">
        <DocumentUpload size={38} variant="Bulk" />
      </div>
      <h2 className="mb-2 text-xl font-bold">فایل صوتی را اینجا رها کنید</h2>
      <p className="mb-6 text-sm leading-7 text-base-content/60">
        یا از طریق دکمه زیر فایل را انتخاب کنید. فرمت‌های MP3، WAV، M4A، OGG،
        FLAC، WEBM و MP4 پشتیبانی می‌شوند.
      </p>
      <button className="btn btn-primary rounded-2xl px-7" onClick={() => inputRef.current?.click()}>
        انتخاب فایل
      </button>
      {file && (
        <div className="glass-chip mx-auto mt-7 flex max-w-lg items-center gap-3 p-3 text-right">
          <Music className="shrink-0 text-primary" size={24} />
          <div className="min-w-0 flex-1">
            <p className="truncate text-sm font-bold">{file.name}</p>
            <p className="text-xs text-base-content/55">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
          </div>
          <button className="btn btn-ghost btn-sm btn-circle" onClick={() => setFile(null)} aria-label="حذف فایل">
            <CloseCircle size={20} />
          </button>
        </div>
      )}
    </div>
  );
}
