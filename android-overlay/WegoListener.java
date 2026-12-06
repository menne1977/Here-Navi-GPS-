package de.menne.gps;

import android.app.Notification;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.Icon;
import android.os.Bundle;
import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;
import android.util.Base64;
import java.io.ByteArrayOutputStream;

/**
 * Liest ausschließlich die laufende Benachrichtigung von HERE WeGo (nächste Abbiegung).
 * Alle anderen Benachrichtigungen werden sofort verworfen. Nichts wird gespeichert oder gesendet.
 */
public class WegoListener extends NotificationListenerService {
    static final String PKG = "com.here.app.maps";
    static volatile String title = "", text = "", icon = "", key = "";
    static volatile boolean active = false;

    @Override public void onListenerConnected() {
        try { for (StatusBarNotification s : getActiveNotifications()) onNotificationPosted(s); } catch (Exception ignored) { }
    }

    @Override public void onListenerDisconnected() { active = false; }

    @Override
    public void onNotificationPosted(StatusBarNotification s) {
        if (s == null || !PKG.equals(s.getPackageName()) || !s.isOngoing()) return;
        Notification n = s.getNotification();
        Bundle x = n.extras;
        CharSequence t = x.getCharSequence(Notification.EXTRA_TITLE), d = x.getCharSequence(Notification.EXTRA_TEXT);
        title = t == null ? "" : t.toString();
        text = d == null ? "" : d.toString();
        icon = png(n.getLargeIcon());
        key = s.getKey();
        active = true;
    }

    @Override
    public void onNotificationRemoved(StatusBarNotification s) {
        if (s != null && s.getKey().equals(key)) { active = false; title = ""; text = ""; icon = ""; }
    }

    private String png(Icon i) {
        if (i == null) return "";
        try {
            Drawable d = i.loadDrawable(this);
            if (d == null) return "";
            Bitmap b = Bitmap.createBitmap(128, 128, Bitmap.Config.ARGB_8888);
            Canvas c = new Canvas(b);
            d.setBounds(0, 0, 128, 128);
            d.draw(c);
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            b.compress(Bitmap.CompressFormat.PNG, 100, o);
            return Base64.encodeToString(o.toByteArray(), Base64.NO_WRAP);
        } catch (Exception e) { return ""; }
    }
}
