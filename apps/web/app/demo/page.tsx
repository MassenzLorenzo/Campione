import { redirect } from "next/navigation";
import { indirizzoStepDemo } from "@/lib/demo/step-demo";

export default function PaginaDemo() {
  redirect(indirizzoStepDemo(1));
}
