import { browserReplay } from "../api/mode";
import { useState } from "react";
import { Button } from "../components/ui";

export default function ApproveBar({ onApprove, onChanges, approveLabel = "Approve", disabled }: { onApprove: () => void; onChanges: (c: string) => void; approveLabel?: string; disabled?: boolean }) {
  const [comment, setComment] = useState("");
  return (
    <div className="mt-5 flex flex-wrap items-center gap-2 border-t border-ink/10 pt-4">
      <Button onClick={onApprove} disabled={disabled}>{approveLabel}</Button>
      {!browserReplay && <>
      <input aria-label="changes" className="min-w-0 flex-1 rounded-lg border border-ink/20 px-3 py-2 text-sm" placeholder="Ask for changes…" value={comment} onChange={(e) => setComment(e.target.value)} />
      <Button kind="ghost" disabled={!comment.trim()} onClick={() => { onChanges(comment); setComment(""); }}>Send</Button>
      </>}
    </div>
  );
}
