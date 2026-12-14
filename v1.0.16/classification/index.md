# Pragmatic BIM Classifications

SKOS vocabularies and mapping bridges for the data contract `Classification` slot.

License: [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) — sourced from [pragmatic-bim-public-rules](https://github.com/simondilhas/pragmatic-bim-public-rules).

## Vocabularies

| Vocabulary | Description |
| --- | --- |
| [Building space activity classification](room-activity.md) | `abstract-room-classification/building_space-activity-classification-en.skos.ttl` |
| [Building space name classification](room-name.md) | `abstract-room-name-classification/building-space-name-classification.skos.ttl` |
| [Separator wall role classification](separator-wall-role.md) | `abstract-separator-classification/separator-wall-role-classification-en.skos.ttl` |
| [Separator slab role classification](separator-slab-role.md) | `abstract-separator-classification/separator-slab-role-classification-en.skos.ttl` |
| [Connection functional type classification](connection-functional-type.md) | `abstract-connector-classification/connection-functional-type-en.skos.ttl` |
| [Construction detail type classification](detail-type.md) | `abstract-detail-type-classification/detail-types.skos.ttl` |
| [Interface function classification](interface-function.md) | `abstract-interface-function-classification/interface-functions.skos.ttl` |
| [Abstract workflow participant roles](roles.md) | `abstract-roles/roles.skos.ttl` |
| [Document function classification](document-function.md) | `abstract-document-function/document-function.skos.ttl` |
| [Abstract use case classification](usecase.md) | `abstract-usecase-classification/usecase-classification.skos.ttl` |
| [Abstract material classification](material.md) | `abstract-material-classification/material-classification.skos.ttl` |
| [Abstract building metrics](building-metric.md) | `abstract-metric-definition/building-metrics.skos.ttl` |
| [Abstract building ratios](building-ratio.md) | `abstract-ratio-definition/building-ratios.skos.ttl` |
| [pragmaticBIM Elementplan elements](elementplan-element.md) | `pragmaticbim-elementplan-classification/elementplan-elements.skos.ttl` |
| [Abstract floor covering products](floor-covering-product.md) | `abstract-covering-product-classification/floor-covering-products.skos.ttl` |
| [Abstract outdoor floor surfaces](outdoor-floor-surface.md) | `abstract-covering-product-classification/outdoor-floor-surfaces.skos.ttl` |
| [Abstract wall covering products](wall-covering-product.md) | `abstract-covering-product-classification/wall-covering-products.skos.ttl` |
| [Abstract ceiling covering products](ceiling-covering-product.md) | `abstract-covering-product-classification/ceiling-covering-products.skos.ttl` |
| [Abstract facade covering products](facade-covering-product.md) | `abstract-covering-product-classification/facade-covering-products.skos.ttl` |
| [Abstract roof covering products](roof-covering-product.md) | `abstract-covering-product-classification/roof-covering-products.skos.ttl` |
| [Abstract foundation products](foundation-product.md) | `abstract-foundation-product-classification/foundation-products.skos.ttl` |
| [Abstract site facility products](site-facility-product.md) | `abstract-site-setup-classification/site-setup-products.skos.ttl` |
| [Abstract site conditions](site-condition.md) | `abstract-site-condition-classification/site-conditions.skos.ttl` |
| [Abstract wall separator products](wall-separator-product.md) | `abstract-separator-product-classification/wall-separator-products.skos.ttl` |
| [Abstract construction methods](construction-method.md) | `abstract-construction-method-classification/construction-methods.skos.ttl` |
| [Abstract construction trades](trade.md) | `abstract-trade-classification/trades.skos.ttl` |
| [Abstract construction tolerances](tolerance.md) | `abstract-tolerance-classification/tolerances.skos.ttl` |
| [KBOB ecobilans construction materials](kbob-ecobilans-baumat.md) | `mapping/kbob-ecobilans-baumat.skos.ttl` |
| [Abstract slab separator products](slab-separator-product.md) | `abstract-separator-product-classification/slab-separator-products.skos.ttl` |
| [Abstract door connector products](door-connector-product.md) | `abstract-connector-product-classification/door-connector-products.skos.ttl` |
| [Abstract window connector products](window-connector-product.md) | `abstract-connector-product-classification/window-connector-products.skos.ttl` |
| [Abstract column products](column-product.md) | `abstract-member-product-classification/column-products.skos.ttl` |
| [Abstract beam products](beam-product.md) | `abstract-member-product-classification/beam-products.skos.ttl` |
| [Abstract stair products](stair-product.md) | `abstract-member-product-classification/stair-products.skos.ttl` |
| [Abstract railing products](railing-product.md) | `abstract-member-product-classification/railing-products.skos.ttl` |
| [Abstract joint products](joint-product.md) | `abstract-joint-product-classification/joint-products.skos.ttl` |
| [Abstract MEP unit products](mep-unit-product.md) | `abstract-mep-product-classification/mep-unit-products.skos.ttl` |
| [Abstract MEP terminal products](mep-terminal-product.md) | `abstract-mep-product-classification/mep-terminal-products.skos.ttl` |
| [Abstract person relationship types](person-relationship-type.md) | `abstract-person-relationship-classification/person-relationship-type.skos.ttl` |
| [Abstract topic classification](topic.md) | `abstract-topic-classification/topic-classification.skos.ttl` |
| [Abstract company sector classification](company-sector.md) | `abstract-company-sector-classification/company-sector-classification.skos.ttl` |
| [Abstract domain classification](domain.md) | `abstract-domain-classification/domain-classification.skos.ttl` |
| [Abstract model classification](model.md) | `abstract-model-classification/model-classification.skos.ttl` |
| [Abstract use classification](use.md) | `abstract-use-classification/use-classification.skos.ttl` |
| [Abstract cost project types](cost-project-type.md) | `abstract-cost-classification/cost-project-types.skos.ttl` |
| [Abstract cost groups](cost-group.md) | `abstract-cost-classification/cost-groups.skos.ttl` |

## Mappings

| Mapping | Description |
| --- | --- |
| [Person relationship type to target kind mapping](mapping-person-relationship-type-to-target-kind.md) | `mapping/person-relationship-type-to-target-kind.mapping.ttl` |
| [Connection functional type to physical type mapping](mapping-connection-functional-to-physical-type.md) | `mapping/connection-functional-to-physical-type.mapping.ttl` |
| [Detail-type endpoints to Elementplan elements mapping](mapping-detail-type-endpoints-to-elementplan-elements.md) | `mapping/detail-type-endpoints-to-elementplan-elements.mapping.ttl` |
| [MEP product to connection functional type mapping](mapping-mep-product-to-connection-functional-type.md) | `mapping/mep-product-to-connection-functional-type.mapping.ttl` |
| [MEP product to IFC class mapping](mapping-mep-product-to-ifc-class.md) | `mapping/mep-product-to-ifc-class.mapping.ttl` |
| [Separator role to space activity mapping](mapping-separator-role-to-space-activity.md) | `mapping/separator-role-to-space-activity.mapping.ttl` |
| [Room activity to D0165 mapping](mapping-room-activity-to-d0165.md) | `mapping/abstract-room-classification-to-d0165.mapping.ttl` |
| [D0165 to room activity mapping](mapping-d0165-to-room-activity.md) | `mapping/d0165-to-abstract-room-classification.mapping.ttl` |
| [Room activity to SIA 416 mapping](mapping-room-activity-to-sia416.md) | `mapping/abstract-room-classification-to-sia416.mapping.ttl` |
| [Room name to space activity mapping](mapping-room-name-to-activity.md) | `mapping/abstract-room-name-to-space-activity.mapping.ttl` |
| [Room name notation v1 to v2 mapping](mapping-room-name-notation-v1-to-v2.md) | `mapping/room-name-notation-v1-to-v2.mapping.ttl` |
| [armasuisse room name to abstract room name mapping](mapping-armasuisse-room-name-to-room-name.md) | `mapping/armasuisse-room-name-to-abstract-room-name.mapping.ttl` |
| [Outdoor floor surfaces to outdoor room name mapping](mapping-outdoor-floor-surfaces-to-outdoor-room-name.md) | `mapping/outdoor-floor-surfaces-to-outdoor-room-name.mapping.ttl` |
| [Roof covering products to outdoor room name mapping](mapping-roof-covering-products-to-outdoor-room-name.md) | `mapping/roof-covering-products-to-outdoor-room-name.mapping.ttl` |
| [Abstract roles to BKP mapping](mapping-roles-to-bkp.md) | `mapping/abstract-roles-to-bkp.mapping.ttl` |
| [Abstract model to domain mapping](mapping-model-to-domain.md) | `mapping/abstract-model-to-domain.mapping.ttl` |
| [Abstract model to BKP delivered-by mapping](mapping-model-to-bkp-delivered-by.md) | `mapping/abstract-model-to-bkp-delivered-by.mapping.ttl` |
| [Abstract model to BKP delivered-from mapping](mapping-model-to-bkp-delivered-from.md) | `mapping/abstract-model-to-bkp-delivered-from.mapping.ttl` |
| [Abstract material to Uniclass Ma mapping](mapping-material-to-uniclass-ma.md) | `mapping/abstract-material-to-uniclass-ma.mapping.ttl` |
| [KBOB document types to document function mapping](mapping-kbob-document-types-to-document-function.md) | `mapping/kbob-document-types-to-document-function.mapping.ttl` |
| [Abstract building metrics to SIA 416 mapping](mapping-metric-to-sia416.md) | `mapping/abstract-metric-to-sia416.mapping.ttl` |
| [Abstract building metrics to DIN 277 mapping](mapping-metric-to-din277.md) | `mapping/abstract-metric-to-din277.mapping.ttl` |
| [Abstract building metrics to ISO 9836 mapping](mapping-metric-to-iso9836.md) | `mapping/abstract-metric-to-iso9836.mapping.ttl` |
| [pragmaticBIM Elementplan elements to products mapping](mapping-elementplan-elements-to-products.md) | `mapping/elementplan-elements-to-products.mapping.ttl` |
| [Abstract building metrics to RICS IPMS mapping](mapping-metric-to-rics-ipms.md) | `mapping/abstract-metric-to-rics-ipms.mapping.ttl` |
| [Abstract building ratios to SIA 416 mapping](mapping-ratio-to-sia416.md) | `mapping/abstract-ratio-to-sia416.mapping.ttl` |
| [qto_buccaneer to abstract building metrics mapping](mapping-qto-buccaneer-to-metric.md) | `mapping/qto-buccaneer-to-abstract-metric.mapping.ttl` |
| [qto_buccaneer to abstract building ratios mapping](mapping-qto-buccaneer-to-ratio.md) | `mapping/qto-buccaneer-to-abstract-ratio.mapping.ttl` |
| [Abstract covering products to material mapping](mapping-covering-products-to-material.md) | `mapping/abstract-covering-products-to-material.mapping.ttl` |
| [Abstract covering products to BKP mapping](mapping-covering-products-to-bkp.md) | `mapping/abstract-covering-products-to-bkp.mapping.ttl` |
| [Abstract covering products to DIN 276 mapping](mapping-covering-products-to-din276.md) | `mapping/abstract-covering-products-to-din276.mapping.ttl` |
| [Abstract covering products to ÖNORM B 1801 mapping](mapping-covering-products-to-onorm-b1801.md) | `mapping/abstract-covering-products-to-onorm-b1801.mapping.ttl` |
| [Abstract foundation products to BKP mapping](mapping-foundation-products-to-bkp.md) | `mapping/abstract-foundation-products-to-bkp.mapping.ttl` |
| [Abstract foundation products to DIN 276 mapping](mapping-foundation-products-to-din276.md) | `mapping/abstract-foundation-products-to-din276.mapping.ttl` |
| [Abstract foundation products to ÖNORM B 1801 mapping](mapping-foundation-products-to-onorm-b1801.md) | `mapping/abstract-foundation-products-to-onorm-b1801.mapping.ttl` |
| [Abstract roof covering products to BKP mapping](mapping-roof-covering-products-to-bkp.md) | `mapping/abstract-roof-covering-products-to-bkp.mapping.ttl` |
| [Abstract roof covering products to DIN 276 mapping](mapping-roof-covering-products-to-din276.md) | `mapping/abstract-roof-covering-products-to-din276.mapping.ttl` |
| [Abstract roof covering products to ÖNORM B 1801 mapping](mapping-roof-covering-products-to-onorm-b1801.md) | `mapping/abstract-roof-covering-products-to-onorm-b1801.mapping.ttl` |
| [Abstract MEP products to BKP mapping](mapping-mep-products-to-bkp.md) | `mapping/abstract-mep-products-to-bkp.mapping.ttl` |
| [Abstract MEP products to DIN 276 mapping](mapping-mep-products-to-din276.md) | `mapping/abstract-mep-products-to-din276.mapping.ttl` |
| [Abstract MEP products to ÖNORM B 1801 mapping](mapping-mep-products-to-onorm-b1801.md) | `mapping/abstract-mep-products-to-onorm-b1801.mapping.ttl` |
| [Abstract separator products to material mapping](mapping-separator-products-to-material.md) | `mapping/abstract-separator-products-to-material.mapping.ttl` |
| [Abstract separator products to BKP mapping](mapping-separator-products-to-bkp.md) | `mapping/abstract-separator-products-to-bkp.mapping.ttl` |
| [Abstract separator products to DIN 276 mapping](mapping-separator-products-to-din276.md) | `mapping/abstract-separator-products-to-din276.mapping.ttl` |
| [Abstract separator products to ÖNORM B 1801 mapping](mapping-separator-products-to-onorm-b1801.md) | `mapping/abstract-separator-products-to-onorm-b1801.mapping.ttl` |
| [Abstract connector products to material mapping](mapping-connector-products-to-material.md) | `mapping/abstract-connector-products-to-material.mapping.ttl` |
| [Joint products to material mapping](mapping-joint-products-to-material.md) | `mapping/abstract-joint-products-to-material.mapping.ttl` |
| [Joint products to KBOB ecobilans mapping](mapping-joint-products-to-kbob-ecobilans.md) | `mapping/abstract-joint-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract connector products to BKP mapping](mapping-connector-products-to-bkp.md) | `mapping/abstract-connector-products-to-bkp.mapping.ttl` |
| [Abstract connector products to DIN 276 mapping](mapping-connector-products-to-din276.md) | `mapping/abstract-connector-products-to-din276.mapping.ttl` |
| [Abstract connector products to ÖNORM B 1801 mapping](mapping-connector-products-to-onorm-b1801.md) | `mapping/abstract-connector-products-to-onorm-b1801.mapping.ttl` |
| [Abstract slab separator products to KBOB ecobilans mapping](mapping-slab-separator-products-to-kbob-ecobilans.md) | `mapping/abstract-slab-separator-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract window connector products to KBOB ecobilans mapping](mapping-window-connector-products-to-kbob-ecobilans.md) | `mapping/abstract-window-connector-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract facade covering products to KBOB ecobilans mapping](mapping-facade-covering-products-to-kbob-ecobilans.md) | `mapping/abstract-facade-covering-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract roof covering products to KBOB ecobilans mapping](mapping-roof-covering-products-to-kbob-ecobilans.md) | `mapping/abstract-roof-covering-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract floor covering products to KBOB ecobilans mapping](mapping-floor-covering-products-to-kbob-ecobilans.md) | `mapping/abstract-floor-covering-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract wall covering products to KBOB ecobilans mapping](mapping-wall-covering-products-to-kbob-ecobilans.md) | `mapping/abstract-wall-covering-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract ceiling covering products to KBOB ecobilans mapping](mapping-ceiling-covering-products-to-kbob-ecobilans.md) | `mapping/abstract-ceiling-covering-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract wall separator products to KBOB ecobilans mapping](mapping-wall-separator-products-to-kbob-ecobilans.md) | `mapping/abstract-wall-separator-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract door connector products to KBOB ecobilans mapping](mapping-door-connector-products-to-kbob-ecobilans.md) | `mapping/abstract-door-connector-products-to-kbob-ecobilans.mapping.ttl` |
| [Abstract use to space activity mapping](mapping-use-to-space-activity.md) | `mapping/abstract-use-to-space-activity.mapping.ttl` |
| [Abstract use to SIA 416 mapping](mapping-use-to-sia416.md) | `mapping/abstract-use-to-sia416.mapping.ttl` |
| [Abstract use to SIA 380/1 building category mapping](mapping-use-to-sia380-1.md) | `mapping/abstract-use-to-sia380-1.mapping.ttl` |
| [Abstract cost groups to ICMS mapping](mapping-cost-groups-to-icms.md) | `mapping/abstract-cost-groups-to-icms.mapping.ttl` |
| [Abstract cost groups to eBKP-H mapping](mapping-cost-groups-to-ebkp-h.md) | `mapping/abstract-cost-groups-to-ebkp-h.mapping.ttl` |
| [Abstract cost groups to eBKP-T mapping](mapping-cost-groups-to-ebkp-t.md) | `mapping/abstract-cost-groups-to-ebkp-t.mapping.ttl` |
| [Site conditions to site facility products mapping](mapping-site-conditions-to-site-facility-products.md) | `mapping/abstract-site-conditions-to-site-facility-products.mapping.ttl` |
| [Site conditions to connection functional type mapping](mapping-site-conditions-to-connection-functional-type.md) | `mapping/abstract-site-conditions-to-connection-functional-type.mapping.ttl` |
| [Construction methods to products mapping](mapping-construction-methods-to-products.md) | `mapping/construction-methods-to-products.mapping.ttl` |
| [Construction methods to elements mapping](mapping-construction-methods-to-elements.md) | `mapping/construction-methods-to-elements.mapping.ttl` |
