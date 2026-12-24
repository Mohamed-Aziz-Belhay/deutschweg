import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Api, Auth, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';
import { Field } from '../field/field.component';

interface Block { title: string; lines: string[] }

const TEXT: Record<'fr' | 'tn', Block[]> = {
  fr: [
    { title: 'Ce que le site enregistre', lines: [
      'Votre nom, votre adresse e-mail et une empreinte de votre mot de passe (jamais le mot de passe lui-même).',
      'Votre niveau, votre objectif et la date d’examen si vous l’indiquez.',
      'Vos résultats (niveau, compétence, exercice, note, date), vos cartes de révision et les mots que vous ajoutez.',
      'Le texte de vos réponses écrites et de vos conversations avec le tuteur n’est pas enregistré dans la base.',
    ] },
    { title: 'Dans votre navigateur', lines: ['Un jeton de connexion, la langue, le thème et le niveau choisi. Aucun cookie publicitaire.'] },
    { title: 'Services utilisés', lines: [
      'Render héberge le site et Neon la base de données. Leurs journaux techniques peuvent contenir votre adresse IP.',
      'Groq (intelligence artificielle) reçoit ce que vous écrivez au tuteur, au résumé, à la traduction et vos réponses à corriger.',
      'MyMemory ou DeepL peuvent recevoir les textes à traduire. Brevo envoie l’e-mail de réinitialisation.',
      'Les polices de caractères viennent de Google Fonts. La dictée au micro est traitée par votre navigateur, qui peut l’envoyer à son éditeur.',
      'N’écrivez pas d’informations sensibles dans les zones de texte.',
    ] },
    { title: 'Vos droits', lines: [
      'Vos données sont conservées tant que votre compte existe. Vous pouvez le supprimer vous-même ci-dessous.',
      'Pour toute question, contactez l’auteur via github.com/Mohamed-Aziz-Belhay.',
    ] },
  ],
  tn: [
    { title: 'شنوة يسجّل الموقع', lines: [
      'إسمك، الإيميل، وبصمة مشفّرة متاع كلمة السر (كلمة السر بيدها ما تتسجّلش).',
      'المستوى متاعك، الهدف، وتاريخ الامتحان إذا حطّيتو.',
      'النتائج متاعك، بطاقات المراجعة، والكلمات اللي تزيدها.',
      'النصوص اللي تكتبها في الأجوبة وحديثك مع الأستاذ الذكي ما يتسجّلوش في القاعدة.',
    ] },
    { title: 'في المتصفّح متاعك', lines: ['رمز الدخول، اللغة، اللون، والمستوى. ما فمّاش كوكيز متاع إشهار.'] },
    { title: 'الخدمات المستعملة', lines: [
      'Render يستضيف الموقع و Neon قاعدة البيانات. السجلات التقنية متاعهم تنجم يكون فيها عنوان IP متاعك.',
      'Groq (الذكاء الاصطناعي) يوصلو اللي تكتبو للأستاذ، للملخّص، للترجمة، والأجوبة اللي باش تتصلّح.',
      'MyMemory ولا DeepL ينجمو يوصلهم النص اللي باش يترجم. Brevo يبعث إيميل تبديل كلمة السر.',
      'الخطوط جاية من Google Fonts. الميكرو يعالجو المتصفّح متاعك، وينجم يبعثو للشركة متاعو.',
      'ما تكتبش معلومات حساسة في خانات النص.',
    ] },
    { title: 'حقوقك', lines: [
      'المعلومات متاعك تبقى ما دام الحساب موجود. تنجم تمسحو وحدك من اللوطة.',
      'لأي سؤال، اتصل بالمطوّر عبر github.com/Mohamed-Aziz-Belhay.',
    ] },
  ],
};

@Component({
  imports: [FormsModule, T, Field],
  templateUrl: './privacy.component.html',
  styleUrl: './privacy.component.css',
})
export class Privacy {
  private api = inject(Api);
  auth = inject(Auth);
  i18n = inject(I18n);
  text = TEXT;
  confirming = signal(false);
  busy = signal(false);
  error = signal('');
  password = signal('');

  remove() {
    if (this.busy() || !this.password()) return;
    this.busy.set(true);
    this.error.set('');
    this.api.post('/me/delete', { password: this.password() }).subscribe({
      next: () => this.auth.logout(),
      error: (e) => {
        this.busy.set(false);
        this.error.set(e.status === 403 ? this.i18n.t('wrongPassword') : errorText(e));
      },
    });
  }
}
