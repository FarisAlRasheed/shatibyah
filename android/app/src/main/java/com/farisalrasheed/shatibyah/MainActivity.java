package com.farisalrasheed.shatibyah;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        // Ignore the phone's system font size, as the iOS app does: the WebView would otherwise
        // scale every piece of text (up to 200%) without growing the boxes around it, so the
        // layout overflows. The app has its own text size setting.
        getBridge().getWebView().getSettings().setTextZoom(100);
    }
}
