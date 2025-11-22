import { app } from "../../scripts/app.js";
import RESOLUTIONS from "./resolutions.js";

function initializeNode(node) {
    const modelWidget = getNodeWidget(node, 'model');
    const resolutionWidget = getNodeWidget(node, 'resolution');

    if (!modelWidget || !resolutionWidget) {
        return;
    }

    const modelOriginalCallback = modelWidget.callback;

    modelWidget.callback = (model) => {
        modelOriginalCallback?.call(node, model);

        const resolutions = getModelResolutions(model);
        setWidgetOptions(resolutionWidget, resolutions, resolutions[0]);
    };

    const resolutions = getModelResolutions(modelWidget.value);
    setWidgetOptions(
        resolutionWidget,
        resolutions,
        resolutionWidget.value ?? resolutions[0]
    );
}

function getNodeWidget(node, widgetName) {
    return node.widgets?.find(({ name }) => name === widgetName);
}

function getModelResolutions(model) {
    return Object.keys(RESOLUTIONS[model]);
}

function setWidgetOptions(widget, options, value) {
    widget.options.values = options;
    widget.value = value;
    widget.callback?.(value);
}

app.registerExtension({
    name: "comfyui_sahib_nodes.choose_resolution",
    async nodeCreated(node) {
        initializeNode(node);
    },
    loadedGrapNode(node) {
        initializeNode(node);
    }
});
