import SwiftUI

@main
struct WhatToEatApp: App {
    @StateObject private var model = AppModel()

    var body: some Scene {
        WindowGroup {
            ContentView()
                .environmentObject(model)
                #if os(macOS)
                .frame(minWidth: 380, minHeight: 600)
                #endif
        }
        #if os(macOS)
        .defaultSize(width: 1080, height: 820)
        .windowResizability(.contentMinSize)
        #endif
    }
}
